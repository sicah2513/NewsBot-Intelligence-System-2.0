POS = {"good", "great", "positive", "success", "improve", "improved", "encouraging", "strong", "benefit", "help", "win", "won", "expand", "added"}
NEG = {"bad", "poor", "concern", "delay", "risk", "problem", "difficult", "cost", "flood", "loss", "decline"}
def analyze_sentiment(text):
    """Transparent lexicon baseline; not a clinical or nuanced emotion model."""
    words = [w.strip(".,!?;:()").lower() for w in str(text).split()]
    pos = sum(w in POS for w in words)
    neg = sum(w in NEG for w in words)
    score = (pos-neg) / max(1, pos+neg)
    label = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    return {"label": label, "score": round(score, 3), "positive_hits": pos, "negative_hits": neg}
