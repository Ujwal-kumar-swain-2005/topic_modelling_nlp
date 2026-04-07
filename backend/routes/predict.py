"""
Predict route — POST /predict
Predicts the most relevant topic for custom text input.
"""

import os
from flask import Blueprint, request, jsonify

from preprocess import preprocess_text
from lsa_model import TopicModeler

predict_bp = Blueprint("predict", __name__)

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(PROJECT_DIR, "models")


@predict_bp.route("/predict", methods=["POST"])
def predict_topic():
    """
    Predict the topic for input text.

    Request JSON:
        - text (str): Raw text to analyze

    Returns:
        JSON with predicted topic and confidence scores.
    """
    try:
        data = request.get_json(silent=True) or {}
        text = data.get("text", "")

        if not text.strip():
            return jsonify({"error": "No text provided"}), 400

        modeler = TopicModeler.load_model(MODEL_DIR)
        if modeler is None:
            return jsonify({"error": "No trained model found. Please train first."}), 404

        # Preprocess the input text
        processed = preprocess_text(text)
        if not processed.strip():
            return jsonify({"error": "Text is empty after preprocessing"}), 400

        # Predict topic
        result = modeler.predict_topic(processed)

        # Find similar documents
        similar_docs = modeler.find_similar_documents(processed, top_n=5)

        # Enrich similar docs with text snippets if available
        if hasattr(modeler, "_raw_texts"):
            for doc in similar_docs:
                doc_id = doc["doc_id"]
                if doc_id < len(modeler._raw_texts):
                    doc["text_snippet"] = modeler._raw_texts[doc_id][:200] + "..."
                    if modeler._categories and doc_id < len(modeler._categories):
                        doc["category"] = modeler._categories[doc_id]

        result["similar_documents"] = similar_docs
        result["original_text"] = text
        result["processed_text"] = processed

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
