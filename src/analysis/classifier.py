from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class NewsClassifier:
    """Supervised category classifier; confidence is model probability, not certainty."""
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=5000)
        self.model = LogisticRegression(max_iter=1000, random_state=42)
        self.fitted = False
    def fit(self, texts, labels):
        self.model.fit(self.vectorizer.fit_transform(texts), labels)
        self.fitted = True
        return self
    def predict(self, text):
        if not self.fitted: raise RuntimeError("Call fit before predict.")
        probs = self.model.predict_proba(self.vectorizer.transform([text]))[0]
        i = probs.argmax()
        return {"category": str(self.model.classes_[i]), "confidence": float(probs[i]), "probabilities": {str(c): float(p) for c, p in zip(self.model.classes_, probs)}}
