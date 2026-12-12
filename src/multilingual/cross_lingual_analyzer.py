from collections import Counter
def compare_languages(df):
    return {"article_count_by_language": dict(Counter(df["language"].fillna("unknown"))), "categories_by_language": df.groupby(["language", "category"]).size().to_dict()}
