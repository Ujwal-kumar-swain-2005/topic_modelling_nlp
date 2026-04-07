"""
LSA Topic Modeling Module.
Includes: LSA (TruncatedSVD), NMF comparison, KMeans clustering,
cosine similarity search, and model persistence.
"""

import os
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD, NMF
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.manifold import TSNE
from sklearn.preprocessing import normalize


class TopicModeler:
    """
    Unified topic modeling class supporting LSA, NMF, KMeans clustering,
    and cosine similarity search.
    """

    def __init__(self, num_topics: int = 6, max_features: int = 5000):
        """
        Initialize the topic modeler.

        Args:
            num_topics: Number of topics to extract
            max_features: Maximum number of features for TF-IDF
        """
        self.num_topics = num_topics
        self.max_features = max_features

        # TF-IDF Vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=self.max_features,
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.95,
            sublinear_tf=True
        )

        # Models
        self.lsa_model = None
        self.nmf_model = None
        self.kmeans_model = None

        # Matrices
        self.tfidf_matrix = None
        self.lsa_doc_topics = None
        self.nmf_doc_topics = None
        self.cluster_labels = None
        self.tsne_coords = None

        # Feature names
        self.feature_names = None

        # Training state
        self.is_trained = False

    def fit(self, processed_texts: list) -> dict:
        """
        Train all models on preprocessed texts.

        Args:
            processed_texts: List of preprocessed text strings

        Returns:
            Dictionary with training results
        """
        # Step 1: TF-IDF Vectorization
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(processed_texts)
        self.feature_names = self.tfidf_vectorizer.get_feature_names_out()

        # Step 2: LSA (TruncatedSVD)
        self.lsa_model = TruncatedSVD(
            n_components=self.num_topics,
            algorithm="randomized",
            n_iter=10,
            random_state=42
        )
        self.lsa_doc_topics = self.lsa_model.fit_transform(self.tfidf_matrix)

        # Step 3: NMF for comparison
        self.nmf_model = NMF(
            n_components=self.num_topics,
            init="nndsvd",
            max_iter=300,
            random_state=42
        )
        self.nmf_doc_topics = self.nmf_model.fit_transform(self.tfidf_matrix)

        # Step 4: KMeans clustering on LSA document-topic vectors
        normalized_doc_topics = normalize(self.lsa_doc_topics)
        self.kmeans_model = KMeans(
            n_clusters=self.num_topics,
            random_state=42,
            n_init=10,
            max_iter=300
        )
        self.cluster_labels = self.kmeans_model.fit_predict(normalized_doc_topics)

        # Step 5: t-SNE for 2D visualization (on a sample for speed)
        sample_size = min(2000, len(processed_texts))
        indices = np.random.RandomState(42).choice(
            len(processed_texts), sample_size, replace=False
        )
        sample_doc_topics = normalized_doc_topics[indices]
        tsne = TSNE(
            n_components=2,
            random_state=42,
            perplexity=min(30, sample_size - 1)
        )
        self.tsne_coords = tsne.fit_transform(sample_doc_topics)
        self._tsne_indices = indices

        self.is_trained = True

        return {
            "num_topics": self.num_topics,
            "num_documents": len(processed_texts),
            "vocabulary_size": len(self.feature_names),
            "explained_variance": self.get_explained_variance(),
        }

    def get_lsa_topics(self, num_words: int = 10) -> list:
        """Get top words for each LSA topic."""
        if not self.is_trained:
            return []

        topics = []
        for idx, component in enumerate(self.lsa_model.components_):
            top_word_indices = component.argsort()[-num_words:][::-1]
            top_words = [
                {"word": self.feature_names[i], "weight": float(component[i])}
                for i in top_word_indices
            ]
            topics.append({
                "id": idx,
                "name": f"Topic {idx + 1}",
                "words": top_words,
                "variance": float(self.lsa_model.explained_variance_ratio_[idx])
            })
        return topics

    def get_nmf_topics(self, num_words: int = 10) -> list:
        """Get top words for each NMF topic."""
        if not self.is_trained:
            return []

        topics = []
        for idx, component in enumerate(self.nmf_model.components_):
            top_word_indices = component.argsort()[-num_words:][::-1]
            top_words = [
                {"word": self.feature_names[i], "weight": float(component[i])}
                for i in top_word_indices
            ]
            topics.append({
                "id": idx,
                "name": f"Topic {idx + 1}",
                "words": top_words
            })
        return topics

    def get_explained_variance(self) -> dict:
        """Get explained variance ratio for LSA."""
        if not self.is_trained:
            return {}

        ratios = self.lsa_model.explained_variance_ratio_
        return {
            "per_topic": [float(r) for r in ratios],
            "cumulative": float(np.sum(ratios)),
            "total_variance_explained": f"{np.sum(ratios) * 100:.2f}%"
        }

    def predict_topic(self, processed_text: str) -> dict:
        """
        Predict the most relevant topic for a given preprocessed text.

        Args:
            processed_text: Preprocessed text string

        Returns:
            Dictionary with predicted topic and scores
        """
        if not self.is_trained:
            return {"error": "Model not trained"}

        # Transform text through TF-IDF
        tfidf_vec = self.tfidf_vectorizer.transform([processed_text])

        # Project into LSA topic space
        topic_scores = self.lsa_model.transform(tfidf_vec)[0]

        # Get the dominant topic
        abs_scores = np.abs(topic_scores)
        dominant_topic = int(np.argmax(abs_scores))

        # Get topic words for the predicted topic
        lsa_topics = self.get_lsa_topics()
        predicted_topic = lsa_topics[dominant_topic] if dominant_topic < len(lsa_topics) else {}

        return {
            "predicted_topic_id": dominant_topic,
            "predicted_topic_name": f"Topic {dominant_topic + 1}",
            "topic_scores": [
                {"topic": f"Topic {i + 1}", "score": float(abs_scores[i])}
                for i in range(len(abs_scores))
            ],
            "top_words": predicted_topic.get("words", []),
            "confidence": float(abs_scores[dominant_topic] / (np.sum(abs_scores) + 1e-10))
        }

    def get_document_topics(self, limit: int = 100, offset: int = 0) -> list:
        """
        Get document-topic assignments with cluster labels.

        Args:
            limit: Number of documents to return
            offset: Starting index

        Returns:
            List of document-topic dictionaries
        """
        if not self.is_trained:
            return []

        end = min(offset + limit, len(self.lsa_doc_topics))
        results = []

        for i in range(offset, end):
            abs_scores = np.abs(self.lsa_doc_topics[i])
            dominant = int(np.argmax(abs_scores))
            results.append({
                "doc_id": i,
                "dominant_topic": dominant,
                "topic_name": f"Topic {dominant + 1}",
                "cluster": int(self.cluster_labels[i]),
                "topic_scores": [float(s) for s in abs_scores]
            })

        return results

    def find_similar_documents(self, text: str, top_n: int = 5) -> list:
        """
        Find documents most similar to the input text using cosine similarity.

        Args:
            text: Preprocessed text string
            top_n: Number of similar documents to return

        Returns:
            List of similar document indices and scores
        """
        if not self.is_trained:
            return []

        tfidf_vec = self.tfidf_vectorizer.transform([text])
        similarities = cosine_similarity(tfidf_vec, self.tfidf_matrix).flatten()

        top_indices = similarities.argsort()[-top_n:][::-1]
        return [
            {"doc_id": int(idx), "similarity": float(similarities[idx])}
            for idx in top_indices
        ]

    def get_tsne_data(self) -> list:
        """Get t-SNE 2D coordinates for visualization."""
        if not self.is_trained or self.tsne_coords is None:
            return []

        results = []
        for i, idx in enumerate(self._tsne_indices):
            results.append({
                "x": float(self.tsne_coords[i, 0]),
                "y": float(self.tsne_coords[i, 1]),
                "cluster": int(self.cluster_labels[idx]),
                "dominant_topic": int(np.argmax(np.abs(self.lsa_doc_topics[idx]))),
                "doc_id": int(idx)
            })
        return results

    def save_model(self, model_dir: str) -> str:
        """Save trained models to disk."""
        os.makedirs(model_dir, exist_ok=True)
        filepath = os.path.join(model_dir, "topic_modeler.pkl")
        with open(filepath, "wb") as f:
            pickle.dump(self, f)
        return filepath

    @staticmethod
    def load_model(model_dir: str) -> "TopicModeler":
        """Load a trained model from disk."""
        filepath = os.path.join(model_dir, "topic_modeler.pkl")
        if not os.path.exists(filepath):
            return None
        with open(filepath, "rb") as f:
            return pickle.load(f)
