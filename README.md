# NewsBot Intelligence System 2.0

**Student:** Shanika Smith  
**Course:** ITAI 2373  
**Project type:** Individual capstone

NewsBot 2.0 is a modular educational news-analysis prototype. It demonstrates supervised news categorization with confidence scores, LDA topic discovery, lexicon sentiment, rule-based entity candidates, extractive summaries, TF-IDF similarity search, language heuristics, a translation adapter, and a conversational query interface.

## Project contents
- `app.py` — Streamlit application
- `src/` — analysis, text processing, language model, multilingual, and conversation modules
- `data/raw/sample_news_articles.csv` — 12 synthetic classroom articles
- `tests/` — core unit tests
- `docs/` — technical, API, deployment, user, ethics, and ROI documentation
- `config/` — application settings and API-key template

## Quick start
1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run the app: `streamlit run app.py`.
5. Run tests: `pytest -q`.

## Features and limitations
- Classification: TF-IDF + logistic regression. Confidence is a model probability, not guaranteed correctness.
- Topics: LDA topic terms are exploratory and sensitive to the small sample size.
- Sentiment: small transparent word lexicon; not robust to sarcasm, negation, or nuanced language.
- Entities: simple rule-based candidates, not full production NER.
- Summary: extractive sentence selection, not generative factual synthesis.
- Search: TF-IDF cosine similarity; lexical retrieval rather than transformer embeddings.
- Multilingual: basic keyword language heuristic. Translation adapter returns original text unless a provider is configured.
- Conversation: intent routing for topic, sentiment, search, and overview questions.

## Dataset
The included 12 records are **synthetic sample articles** written for this classroom demonstration. They are not real journalism or an instructor-approved benchmark. Replace them with a properly licensed, instructor-approved dataset before claiming real-world performance.

## Academic integrity and AI assistance
This project was prepared with AI assistance. Review, run, understand, and personalize the code and disclose assistance according to instructor policy. Revise the individual contribution and reflection statements so they accurately describe the work personally completed.

## Reports and presentation
The combined PDF package and separate report/presentation files were created in the ChatGPT conversation. Download them there and add them to the `reports/` folder if you want the PDFs and PowerPoint stored directly in this repository. The GitHub repository currently contains the source-code and documentation files.

## Important
Do not commit API keys, virtual environments, cache folders, or private data. The sample articles are synthetic. Model confidence is not proof of correctness, topic terms are exploratory, sentiment/entity extraction are lightweight demonstrations, and translation is not connected to a translation provider. Human review is required.
