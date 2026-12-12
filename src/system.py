import pandas as pd
from src.data_processing.data_validator import validate_articles
from src.analysis.classifier import NewsClassifier
from src.analysis.topic_modeler import TopicModeler
from src.analysis.sentiment_analyzer import analyze_sentiment
from src.analysis.ner_extractor import extract_entities
from src.language_models.summarizer import summarize
from src.language_models.semantic_search import SemanticSearch
from src.language_models.content_enhancer import generate_insights
from src.multilingual.language_detector import detect_language
from src.conversation.query_processor import QueryProcessor

class NewsBotSystem:
    def __init__(self, df):
        validate_articles(df)
        self.df = df.copy()
        self.classifier = NewsClassifier().fit(df.text, df.category)
        self.topic_modeler = TopicModeler(min(4, max(2, len(df)//3)), "lda")
        self.topic_matrix = self.topic_modeler.fit_transform(df.text)
        self.topics = self.topic_modeler.get_topic_words()
        self.search = SemanticSearch().fit((df.title + " " + df.text).tolist())
        self.results = []
        for _, r in df.iterrows():
            pred = self.classifier.predict(r.text)
            sent = analyze_sentiment(r.text)
            self.results.append({"article_id": r.article_id, "title": r.title, "category": r.category, "predicted_category": pred["category"], "confidence": pred["confidence"], "sentiment": sent["label"], "sentiment_score": sent["score"], "summary": summarize(r.text), "entities": extract_entities(r.text), "language_detected": detect_language(r.text), "insight": generate_insights(r.title, r.text, r.category)["insight"]})
        self.conversation = QueryProcessor(self)

    def analyze(self, text, title="User submitted article"):
        p = self.classifier.predict(text)
        s = analyze_sentiment(text)
        return {"title": title, "classification": p, "sentiment": s, "summary": summarize(text), "entities": extract_entities(text), "language": detect_language(text), "insight": generate_insights(title, text, p["category"])["insight"]}
