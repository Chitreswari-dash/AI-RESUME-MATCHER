from sklearn.feature_extraction.text import TfidfVectorizer


def get_tfidf_vectors(resume_text, jd_text):
    """
    Fit a TF-IDF vectoriser on both documents and transform them.

    ngram_range=(1, 2)  → captures single words AND two-word phrases
                           ("machine learning" scores as one feature)
    sublinear_tf=True   → applies log(1+tf) to dampen very frequent terms
    max_features=10000  → vocabulary cap to keep memory reasonable

    Returns:
        vectors        – sparse matrix, shape (2, vocab_size)
        feature_names  – array of vocabulary words/phrases
    """
    vectorizer = TfidfVectorizer(
        max_features=10000,
        ngram_range=(1, 2),
        sublinear_tf=True
    )
    vectors = vectorizer.fit_transform([resume_text, jd_text])
    feature_names = vectorizer.get_feature_names_out()
    return vectors, feature_names
