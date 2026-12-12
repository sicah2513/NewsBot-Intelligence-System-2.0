REQUIRED = {"article_id", "category", "date", "language", "title", "text"}
def validate_articles(df):
    missing = REQUIRED - set(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.empty: raise ValueError("Article dataset cannot be empty")
    if df["text"].fillna("").str.strip().eq("").any(): raise ValueError("Article text cannot be blank")
    return True
