"""
Documents route — GET /documents, POST /upload
Returns document-topic mapping and supports CSV upload.
"""

import os
import pandas as pd
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

from lsa_model import TopicModeler

documents_bp = Blueprint("documents", __name__)

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(PROJECT_DIR, "models")
DATA_DIR = os.path.join(PROJECT_DIR, "data")


@documents_bp.route("/documents", methods=["GET"])
def get_documents():
    """
    Get document-topic assignments.

    Query params:
        - limit (int): Number of documents (default: 50)
        - offset (int): Starting index (default: 0)

    Returns:
        JSON with document-topic assignments.
    """
    try:
        modeler = TopicModeler.load_model(MODEL_DIR)
        if modeler is None:
            return jsonify({"error": "No trained model found. Please train first."}), 404

        limit = request.args.get("limit", 50, type=int)
        offset = request.args.get("offset", 0, type=int)

        doc_topics = modeler.get_document_topics(limit=limit, offset=offset)

        # Enrich with text snippets if available
        if hasattr(modeler, "_raw_texts"):
            for doc in doc_topics:
                doc_id = doc["doc_id"]
                if doc_id < len(modeler._raw_texts):
                    doc["text_snippet"] = modeler._raw_texts[doc_id][:200] + "..."
                    if modeler._categories and doc_id < len(modeler._categories):
                        doc["category"] = modeler._categories[doc_id]

        total_docs = len(modeler.lsa_doc_topics) if modeler.lsa_doc_topics is not None else 0

        return jsonify({
            "documents": doc_topics,
            "total": total_docs,
            "limit": limit,
            "offset": offset
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@documents_bp.route("/documents/tsne", methods=["GET"])
def get_tsne_data():
    """Get t-SNE 2D coordinates for cluster visualization."""
    try:
        modeler = TopicModeler.load_model(MODEL_DIR)
        if modeler is None:
            return jsonify({"error": "No trained model found. Please train first."}), 404

        return jsonify({"data": modeler.get_tsne_data()})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@documents_bp.route("/upload", methods=["POST"])
def upload_dataset():
    """
    Upload a custom CSV dataset.

    Expects a file upload with key 'file'.
    The CSV must have at least a 'text' column.
    """
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        if not file.filename.endswith(".csv"):
            return jsonify({"error": "Only CSV files are supported"}), 400

        filename = secure_filename(file.filename)
        filepath = os.path.join(DATA_DIR, filename)
        os.makedirs(DATA_DIR, exist_ok=True)
        file.save(filepath)

        # Validate the dataset
        df = pd.read_csv(filepath)
        if "text" not in df.columns:
            os.remove(filepath)
            return jsonify({"error": "CSV must have a 'text' column"}), 400

        return jsonify({
            "status": "success",
            "message": f"Dataset '{filename}' uploaded successfully",
            "filename": filename,
            "rows": len(df),
            "columns": list(df.columns)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@documents_bp.route("/datasets", methods=["GET"])
def list_datasets():
    """List available datasets in the data directory."""
    try:
        if not os.path.exists(DATA_DIR):
            return jsonify({"datasets": []})

        datasets = []
        for f in os.listdir(DATA_DIR):
            if f.endswith(".csv"):
                filepath = os.path.join(DATA_DIR, f)
                df = pd.read_csv(filepath, nrows=1)
                size = os.path.getsize(filepath)
                datasets.append({
                    "filename": f,
                    "columns": list(df.columns),
                    "size_mb": round(size / (1024 * 1024), 2)
                })

        return jsonify({"datasets": datasets})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
