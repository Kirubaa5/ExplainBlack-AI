import json
import os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib

class SklearnClassifierBaseline:
    def __init__(self):
        self.vectorizer = None
        self.classifier = None
        self._load_artifacts()

    def _load_artifacts(self):
        try:
            if os.path.exists("ml/preprocessing/vectorizer.joblib") and os.path.exists("ml/preprocessing/classifier.joblib"):
                self.vectorizer = joblib.load("ml/preprocessing/vectorizer.joblib")
                self.classifier = joblib.load("ml/preprocessing/classifier.joblib")
        except Exception:
            pass

    def train(self, dataset_path: str = "ml/datasets/domain_dataset.json"):
        if not os.path.exists(dataset_path):
            raise FileNotFoundError(f"Dataset not found at {dataset_path}")

        with open(dataset_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        texts = [f"{item['reference_statement']} [SEP] {item['student_answer']}" for item in data]
        labels = [item["label"] for item in data]

        self.vectorizer = FeatureUnion([
            ("word_tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=1000)),
            ("char_tfidf", TfidfVectorizer(analyzer="char", ngram_range=(2, 4), max_features=1000))
        ])
        self.classifier = LogisticRegression(random_state=42)

        X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.25, random_state=42)

        X_train_vec = self.vectorizer.fit_transform(X_train)
        self.classifier.fit(X_train_vec, y_train)

        X_test_vec = self.vectorizer.transform(X_test)
        preds = self.classifier.predict(X_test_vec)
        acc = accuracy_score(y_test, preds)
        print(f"Baseline Training Accuracy: {acc:.4f}")

        os.makedirs("ml/preprocessing", exist_ok=True)
        joblib.dump(self.vectorizer, "ml/preprocessing/vectorizer.joblib")
        joblib.dump(self.classifier, "ml/preprocessing/classifier.joblib")
        print("Scikit-learn baseline model and vectorizer successfully serialized.")

    def predict(self, reference: str, answer: str) -> str:
        if not self.classifier or not self.vectorizer:
            self._load_artifacts()
            if not self.classifier or not self.vectorizer:
                # Train on the fly if artifacts missing
                self.train()

        text = f"{reference} [SEP] {answer}"
        vec = self.vectorizer.transform([text])
        pred = self.classifier.predict(vec)
        return pred[0]

if __name__ == "__main__":
    baseline = SklearnClassifierBaseline()
    baseline.train()
