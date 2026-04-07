"""
Train route — POST /train
Runs preprocessing + LSA pipeline and returns extracted topics.
"""

import os
import pandas as pd
from flask import Blueprint, request, jsonify

from preprocess import preprocess_corpus
from lsa_model import TopicModeler

train_bp = Blueprint("train", __name__)

# Project paths
BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.dirname(BACKEND_DIR)
DATA_DIR = os.path.join(PROJECT_DIR, "data")
MODEL_DIR = os.path.join(PROJECT_DIR, "models")


@train_bp.route("/train", methods=["POST"])
def train_model():
    """
    Train the LSA model on the dataset.

    Request JSON (optional):
        - num_topics (int): Number of topics (default: 6)
        - max_features (int): Max TF-IDF features (default: 5000)
        - dataset (str): Dataset filename in /data folder (default: news_dataset.csv)

    Returns:
        JSON with training results and extracted topics.
    """
    try:
        data = request.get_json(silent=True) or {}
        num_topics = data.get("num_topics", 6)
        max_features = data.get("max_features", 5000)
        dataset_name = data.get("dataset", "news_dataset.csv")

        # Load dataset
        dataset_path = os.path.join(DATA_DIR, dataset_name)
        if not os.path.exists(dataset_path):
            return jsonify({"error": f"Dataset '{dataset_name}' not found"}), 404

        df = pd.read_csv(dataset_path)

        if "text" not in df.columns:
            return jsonify({"error": "Dataset must have a 'text' column"}), 400

        texts = df["text"].fillna("").tolist()
        categories = df["category"].tolist() if "category" in df.columns else None

        # Preprocess
        processed_texts = preprocess_corpus(texts)

        # Train model
        modeler = TopicModeler(num_topics=num_topics, max_features=max_features)
        results = modeler.fit(processed_texts)

        # Store raw texts and categories for document retrieval
        modeler._raw_texts = texts
        modeler._categories = categories
        modeler._processed_texts = processed_texts

        # Save model
        model_path = modeler.save_model(MODEL_DIR)

        # Get topics
        lsa_topics = modeler.get_lsa_topics()
        nmf_topics = modeler.get_nmf_topics()

        return jsonify({
            "status": "success",
            "message": "Model trained successfully",
            "results": results,
            "lsa_topics": lsa_topics,
            "nmf_topics": nmf_topics,
            "explained_variance": modeler.get_explained_variance(),
            "model_path": model_path
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
