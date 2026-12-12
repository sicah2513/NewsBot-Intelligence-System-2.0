class QueryProcessor:
    def __init__(self, system): self.system = system
    def process(self, query):
        q = str(query).lower()
        if "topic" in q: return {"intent": "topics", "topics": self.system.topics}
        if "positive" in q or "sentiment" in q:
            rows = [r for r in self.system.results if r["sentiment"] == "positive"]
            return {"intent": "sentiment", "articles": rows}
        if "find" in q or "search" in q: return {"intent": "search", "results": self.system.search.search(query)}
        return {"intent": "overview", "article_count": len(self.system.df), "categories": sorted(self.system.df.category.unique().tolist()), "message": "Ask about topics, positive sentiment, or search for an article."}
