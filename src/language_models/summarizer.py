import re
def summarize(text, max_sentences=2):
    """Extractive summary: selects sentences with the most informative word overlap."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", str(text)) if s.strip()]
    if len(sentences) <= max_sentences: return " ".join(sentences)
    words = [re.findall(r"\b[a-zA-Z]{3,}\b", s.lower()) for s in sentences]
    freq = {}
    for ws in words:
        for w in set(ws): freq[w] = freq.get(w, 0) + 1
    scored = [(sum(freq.get(w, 0) for w in ws)/max(1, len(ws)), i, s) for i, (s, ws) in enumerate(zip(sentences, words))]
    chosen = sorted(sorted(scored, reverse=True)[:max_sentences], key=lambda x: x[1])
    return " ".join(x[2] for x in chosen)
