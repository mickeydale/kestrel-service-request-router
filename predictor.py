import re
from pathlib import Path

TEAMS = [
    "Installations", "Repairs", "Consumables", "Billing",
    "Returns & Replacement", "Warranty Claims", "Product Advice",
]

RULES = [
    ("Billing", ("invoice", " gst ", "emi conversion", "coupon", "discount", "double charge", "refund of payment", "paid twice", "double debited", "gst invoice"), "The message describes an invoice, payment, EMI, coupon, GST, or refund issue."),
    ("Warranty Claims", ("warranty", "shield plan", "shield", "claim status", "warranty claim", "warranty certificate", "coverage", "covered under", "registered", "registration"), "The message asks about warranty, Shield coverage, claim status, registration, or a certificate."),
    ("Returns & Replacement", ("return", "cancel and return", "damaged", "missing parts", "wrong item", "wrong product", "scratched", "replacement", "not arrived", "open box", "incomplete", "exchange"), "The message describes cancellation, delivery damage, missing or wrong items, or replacement."),
    ("Consumables", ("spare ", "filter", "candle", "membrane", "jar", "blade", "brush", " amc ", "consumable", "filter kit", "change reminder"), "The message asks for a spare, filter, consumable, kit, or replacement accessory."),
    ("Installations", ("installation", "install ", "demo", "wall mount", "wall-mount", "installer", "technician", "mounting", "reschedule", "slot", "turn up", "turn-up"), "The message asks for installation, demo, mounting, a technician visit, or rescheduling."),
    ("Repairs", ("leak", "gone blank", "display", "noise", "tripping", "mcb", "not working", "error code", "smoke", "burn", "broken", "sparking", "vibration", "doesn't start", "does not start", "heating issue", "making loud", "fault"), "The message reports a fault, breakdown, error, leak, noise, tripping, or blank display."),
    ("Product Advice", ("how to", "how can", "clean", "booklet", "recipe", "safe", "power consumption", "settings", "usage", "operating ", "call me", "pls call me", "please call me", "please call back"), "The message asks for usage, care, safety, consumption, settings, or a call-back for general advice."),
]


def normalize_text(record):
    text = str(record.get("request_text") or "")
    text = text.lower()
    text = text.replace("’", "'").replace("–", "-")
    text = re.sub(r"[^a-z0-9+]+", " ", text)
    return " " + re.sub(r"\s+", " ", text).strip() + " "


def rule_predict(record):
    text = normalize_text(record)
    hits = []
    for team, needles, reason in RULES:
        if any(needle.lower() in text for needle in needles):
            hits.append((team, reason))
    if not hits:
        return None
    # Most specific business-category wins; Repair is not a product-advice signal merely because 'please call back' appears.
    for team in ("Billing", "Warranty Claims", "Returns & Replacement", "Consumables", "Installations", "Repairs", "Product Advice"):
        for hit_team, reason in hits:
            if hit_team == team:
                return team, reason
    return hits[0]


class Predictor:
    def __init__(self):
        self.model = None
        model_path = Path(__file__).with_name("model.joblib")
        if model_path.exists():
            try:
                import joblib
                self.model = joblib.load(model_path)
            except Exception:
                self.model = None

    def predict_one(self, record):
        if self.model is not None:
            text = str(record.get("request_text") or "")
            team = str(self.model.predict([text])[0])
            ruled = rule_predict(record)
            if ruled and ruled[0] == team:
                reason = ruled[1]
            else:
                reason = "A text classifier compared this request with the historical routing labels; no conflicting policy keyword changed the result."
            method = "trained text model"
        else:
            ruled = rule_predict(record)
            if ruled:
                team, reason = ruled
                method = "policy keyword"
            else:
                team = "Repairs"
                reason = "No specific policy phrase matched, so this conservative fallback routes the request to the general fault-handling team."
                method = "safe fallback"
        return {"team": team, "reasons": [reason], "method": method}
