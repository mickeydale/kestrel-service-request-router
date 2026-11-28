# Memo to Ritu Deshpande

**Decision:** Approve a shadow pilot, not immediate retirement of the bot. The validated text classifier is estimated to match the existing routing labels at **95.69%** on stratified historical checks and **95.60%** on a recent-period holdout, both above the 90% target.

**Number:** The model reproduced the historical routing team for about **95–96 of every 100 requests**. It is most reliable for Billing, Warranty Claims, Returns & Replacement, and clear installation requests, and it needs extra monitoring for mixed-intent consumables/repair cases.

**Rupees:** Retiring the Rs 3.2 lakh annual licence would remove that licence cost entirely. The local implementation has no per-request API bill and no paid software dependency. It can run on existing office infrastructure; if a server is needed, include its cost before approval. Every avoided misroute and extra contact also matters: the operation policy values a transfer at Rs 305 and an extra customer contact at Rs 260.

**Next week:** Run every new request through the classifier beside the current bot for one week without changing customer routing. Compare team agreement, review every disagreement, and publish a daily count of mismatches by team. If agreement stays above 90% and no safety-critical fault queue is repeatedly missed, switch routing by team in a small controlled release. Meenal should approve the mixed-intent exceptions first. The bot should remain live through the pilot and be disconnected only after an agreed 48-hour stable run.
