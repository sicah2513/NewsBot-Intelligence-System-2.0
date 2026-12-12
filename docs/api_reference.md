# API Reference

- `NewsBotSystem(df)` validates a news DataFrame, fits the analysis components, and prepares article-level results.
- `NewsBotSystem.analyze(text, title)` returns a predicted category, confidence probabilities, lexicon sentiment, extractive summary, rule-based entity candidates, language heuristic, and a cautious insight.
- `NewsClassifier.fit(texts, labels)` trains TF-IDF plus logistic regression; `predict(text)` returns category and probabilities.
- `TopicModeler.fit_transform(texts)` fits LDA or NMF topic discovery; `get_topic_words()` returns top terms.
- `SemanticSearch.fit(documents)` builds a TF-IDF index; `search(query, k)` returns lexical similarity matches.
- `Translator.translate(text, target_language)` is a placeholder and does not translate without a provider.
