from sklearn.feature_extraction.text import TfidfVectorizer
def extract_tfidf_features(texts, max_features=3000):
    vectorizer = TfidfVectorizer(stop_words="english", max_features=max_features)
    matrix = vectorizer.fit_transform(texts)
    return vectorizer, matrix
