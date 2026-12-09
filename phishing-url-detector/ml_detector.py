"""Train and use a small educational character n-gram URL classifier."""
from pathlib import Path
from urllib.parse import urlparse
import ipaddress
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset.csv"
MODEL_PATH = BASE_DIR / "phishing_model.joblib"


def normalize_url(url: str) -> str:
    value = str(url).strip()
    if not value:
        raise ValueError("URL cannot be empty.")
    if "://" not in value:
        value = "https://" + value
    parsed = urlparse(value)
    if not parsed.hostname:
        raise ValueError("Please enter a valid URL or domain.")
    return value.lower()


def train_model():
    data = pd.read_csv(DATA_PATH)
    if not {"url", "label"}.issubset(data.columns):
        raise ValueError("dataset.csv must contain url and label columns.")
    if data["label"].nunique() < 2:
        raise ValueError("Training data must contain both classes: 0 and 1.")

    X_train, X_test, y_train, y_test = train_test_split(
        data["url"].astype(str), data["label"].astype(int),
        test_size=0.25, random_state=42, stratify=data["label"]
    )
    model = Pipeline([
        ("vectorizer", TfidfVectorizer(analyzer="char", ngram_range=(3, 5),
                                       min_df=1, sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
    ])
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to: {MODEL_PATH}")
    print(f"Demo test accuracy: {accuracy_score(y_test, predictions):.2%}")
    print(classification_report(y_test, predictions,
                                target_names=["Lower-risk examples", "Phishing-like examples"],
                                zero_division=0))
    print("Reminder: this tiny illustrative dataset is not suitable for real-world protection.")
    return model


def load_model():
    if not MODEL_PATH.exists():
        return train_model()
    return joblib.load(MODEL_PATH)


def predict_url(url: str, model=None) -> dict:
    normalized = normalize_url(url)
    model = model or load_model()
    probabilities = model.predict_proba([normalized])[0]
    classes = list(model.classes_)
    phishing_index = classes.index(1)
    score = float(probabilities[phishing_index])
    label = int(model.predict([normalized])[0])
    return {
        "url": normalized,
        "label": label,
        "score": score,
        "verdict": "Phishing-like" if label == 1 else "Lower-risk pattern"
    }


if __name__ == "__main__":
    train_model()
