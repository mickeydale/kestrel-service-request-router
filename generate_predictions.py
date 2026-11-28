import pandas as pd
import joblib


def main():
    test = pd.read_csv("test_unlabelled.csv")
    model = joblib.load("model.joblib")
    predictions = model.predict(test["request_text"].fillna(""))
    submission = pd.DataFrame({"request_id": test["request_id"], "team": predictions})
    submission.to_csv("predictions.csv", index=False)
    print(f"Wrote predictions.csv with {len(submission)} rows")


if __name__ == "__main__":
    main()
