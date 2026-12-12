from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation, NMF

class TopicModeler:
    def __init__(self, n_topics=4, method="lda"):
        self.n_topics = n_topics
        self.method = method.lower()
        self.vectorizer = CountVectorizer(stop_words="english", max_features=3000) if self.method == "lda" else TfidfVectorizer(stop_words="english", max_features=3000)
        self.model = LatentDirichletAllocation(n_components=n_topics, random_state=42) if self.method == "lda" else NMF(n_components=n_topics, random_state=42, init="nndsvda", max_iter=500)
    def fit_transform(self, texts): return self.model.fit_transform(self.vectorizer.fit_transform(texts))
    def get_topic_words(self, n_words=8):
        names = self.vectorizer.get_feature_names_out()
        return {i: [str(names[j]) for j in comp.argsort()[-n_words:][::-1]] for i, comp in enumerate(self.model.components_)}
