from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class SemanticSearch:
    """TF-IDF cosine retrieval baseline (lexical similarity, not transformer embeddings)."""
    def fit(self, documents):
        self.documents = list(documents)
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(self.documents)
        return self
    def search(self, query, k=5):
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        return [{"index": int(i), "score": float(scores[i]), "text": self.documents[i]} for i in scores.argsort()[::-1][:k]]
