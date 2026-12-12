from src.analysis.sentiment_analyzer import analyze_sentiment
def generate_insights(title, text, category):
    sent = analyze_sentiment(text)
    return {"headline": title, "category": category, "sentiment": sent["label"], "insight": f"This {category.lower()} article has a {sent['label']} lexicon signal. Review the original reporting and supporting evidence before drawing conclusions."}
