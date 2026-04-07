"""
Topics route — GET /topics
Returns the list of extracted topics from the trained model.
"""

import os
from flask import Blueprint, jsonify

from lsa_model import TopicModeler

topics_bp = Blueprint("topics", __name__)

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(PROJECT_DIR, "models")


@topics_bp.route("/topics", methods=["GET"])
def get_topics():
    """
    Get extracted topics from the trained model.

    Returns:
        JSON with LSA topics, NMF topics, and explained variance.
    """
    try:
        modeler = TopicModeler.load_model(MODEL_DIR)
        if modeler is None:
            return jsonify({"error": "No trained model found. Please train first."}), 404

        return jsonify({
            "lsa_topics": modeler.get_lsa_topics(),
            "nmf_topics": modeler.get_nmf_topics(),
            "explained_variance": modeler.get_explained_variance(),
            "num_topics": modeler.num_topics
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
