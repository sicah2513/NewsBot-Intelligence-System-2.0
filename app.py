import streamlit as st
import pandas as pd
from config.settings import DATA_PATH
from src.system import NewsBotSystem

st.set_page_config(page_title="NewsBot Intelligence 2.0", page_icon="📰", layout="wide")
st.title("📰 NewsBot Intelligence System 2.0")
st.caption("Individual NLP capstone demonstration | Shanika Smith | Educational sample dataset")

@st.cache_resource
def load_system():
    data = pd.read_csv(DATA_PATH)
    return data, NewsBotSystem(data)

df, bot = load_system()
a, b, c = st.columns(3)
a.metric("Sample articles", len(df))
b.metric("Categories", df.category.nunique())
c.metric("Languages", df.language.nunique())

tab1, tab2, tab3, tab4 = st.tabs(["Dashboard", "Analyze article", "Ask NewsBot", "Topics & languages"])
with tab1:
    st.subheader("Article collection")
    st.dataframe(df[["date", "language", "category", "title"]], use_container_width=True)
    st.subheader("Analysis results")
    st.dataframe(pd.DataFrame(bot.results)[["title", "predicted_category", "confidence", "sentiment", "language_detected"]], use_container_width=True)
with tab2:
    title = st.text_input("Article headline")
    text = st.text_area("Paste article text", height=180)
    if st.button("Analyze article"):
        if text.strip():
            r = bot.analyze(text, title or "User submitted article")
            st.write("**Predicted category:**", r["classification"]["category"], f"({r['classification']['confidence']:.1%} model confidence)")
            st.write("**Sentiment:**", r["sentiment"])
            st.write("**Language:**", r["language"])
            st.write("**Summary:**", r["summary"])
            st.write("**Entities:**", ", ".join(r["entities"]) or "No rule-based entities found")
            st.info(r["insight"])
        else:
            st.warning("Enter article text first.")
with tab3:
    q = st.text_input("Ask a question", placeholder="Show positive news about technology")
    if st.button("Ask"):
        st.json(bot.conversation.process(q))
    st.caption("Try: 'show topics', 'find articles about schools', or 'show positive news'.")
with tab4:
    st.subheader("LDA topic terms")
    for k, v in bot.topics.items():
        st.write(f"**Topic {k+1}:** " + ", ".join(v))
    st.subheader("Language coverage")
    st.json(bot.df.groupby("language").size().to_dict())
    st.caption("Translation adapter is intentionally not connected to an external provider; it reports this limitation.")
