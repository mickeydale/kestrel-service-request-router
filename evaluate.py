import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import accuracy_score
from predictor import rule_predict

CANONICAL = {"Filters & Consumables": "Consumables", "Installs & Demo": "Installations"}


def build_model():
    features = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, max_features=50000)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, max_features=50000)),
    ])
    return Pipeline([("text", features), ("classifier", LinearSVC(C=1.0))])


def hybrid_predict(model, frame):
    return model.predict(frame["request_text"].fillna(""))


def main():
    train = pd.read_csv("train.csv")
    train["label"] = train["team_label"].replace(CANONICAL)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=2026)
    scores = []
    for fold, (train_idx, test_idx) in enumerate(cv.split(train, train["label"]), 1):
        model = build_model()
        fit = train.iloc[train_idx]
        hold = train.iloc[test_idx].reset_index(drop=True)
        model.fit(fit["request_text"].fillna(""), fit["label"])
        pred = hybrid_predict(model, hold)
        score = accuracy_score(hold["label"], pred)
        scores.append(score)
        print(f"Fold {fold}: {score:.4f}")
    print(f"Mean 5-fold text-model accuracy: {sum(scores)/len(scores):.4f}")

    fit = train[train["created_at_ist"] < "2026-04-01"]
    hold = train[train["created_at_ist"] >= "2026-04-01"]
    model = build_model()
    model.fit(fit["request_text"].fillna(""), fit["label"])
    pred = hybrid_predict(model, hold.reset_index(drop=True))
    print(f"Recent 3-month temporal holdout accuracy: {accuracy_score(hold['label'], pred):.4f} (n={len(hold)})")


if __name__ == "__main__":
    main()
