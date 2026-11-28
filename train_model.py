import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC

CANONICAL = {
    "Filters & Consumables": "Consumables",
    "Installs & Demo": "Installations",
}


def main():
    train = pd.read_csv("train.csv")
    train["label"] = train["team_label"].replace(CANONICAL)
    features = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, max_features=50000)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, max_features=50000)),
    ])
    model = Pipeline([("text", features), ("classifier", LinearSVC(C=1.0))])
    model.fit(train["request_text"].fillna(""), train["label"])
    joblib.dump(model, "model.joblib")
    print("Saved model.joblib")


if __name__ == "__main__":
    main()
