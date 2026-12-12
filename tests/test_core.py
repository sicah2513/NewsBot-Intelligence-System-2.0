import pandas as pd
from src.data_processing.data_validator import validate_articles
from src.analysis.sentiment_analyzer import analyze_sentiment
from src.language_models.summarizer import summarize

def test_validate_articles_accepts_required_columns():
    df = pd.DataFrame([{"article_id":"1", "category":"News", "date":"2026-01-01", "language":"en", "title":"Title", "text":"A sample article."}])
    assert validate_articles(df)

def test_sentiment_is_neutral_without_lexicon_hits():
    assert analyze_sentiment("The report contains details.")["label"] == "neutral"

def test_summarizer_returns_short_text():
    assert summarize("One sentence.") == "One sentence."
