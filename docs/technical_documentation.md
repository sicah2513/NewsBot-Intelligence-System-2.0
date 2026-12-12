# Technical Documentation

## Architecture
The Streamlit interface in `app.py` loads the CSV dataset and initializes `NewsBotSystem`. The system validates required columns, trains a TF-IDF/logistic-regression classifier, fits an LDA topic model, creates a TF-IDF cosine-similarity index, and generates per-article outputs.

## Analysis modules
- Classification: TF-IDF features with logistic regression.
- Topic discovery: Latent Dirichlet Allocation (LDA).
- Sentiment: transparent word-list scoring.
- Entity candidates: small regular-expression pattern list.
- Summarization: extractive sentence selection based on word overlap.
- Search: TF-IDF cosine similarity, not transformer semantic embeddings.
- Multilingual support: simple language keyword heuristic; translation is a placeholder.
- Conversation: keyword-based intent routing.

## Data and limitations
The 12 supplied records are synthetic educational examples. Results are demonstrations, not validated measurements or current journalism. Model probabilities are not certainty. Small data size and simple rules can produce errors. Human review, data rights, privacy, and source verification are required before real-world use.
