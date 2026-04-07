"""
Flask Application Entry Point.
Serves the NLP Topic Modeling API on port 5000.
"""

import os
import sys

# Add backend directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, jsonify
from flask_cors import CORS

from routes.train import train_bp
from routes.topics import topics_bp
from routes.predict import predict_bp
from routes.documents import documents_bp


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    CORS(app, resources={r"/*": {"origins": "*"}})
    
    # Configuration
    app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50MB max upload
    
    # Register blueprints
    app.register_blueprint(train_bp)
    app.register_blueprint(topics_bp)
    app.register_blueprint(predict_bp)
    app.register_blueprint(documents_bp)
    
    # Health check endpoint
    @app.route("/", methods=["GET"])
    def health():
        return jsonify({
            "status": "healthy",
            "service": "NLP Topic Modeling API",
            "version": "1.0.0",
            "endpoints": {
                "POST /train": "Train LSA model on dataset",
                "GET /topics": "Get extracted topics",
                "POST /predict": "Predict topic for text",
                "GET /documents": "Get document-topic mapping",
                "GET /documents/tsne": "Get t-SNE visualization data",
                "POST /upload": "Upload custom CSV dataset",
                "GET /datasets": "List available datasets"
            }
        })
    
    return app


if __name__ == "__main__":
    app = create_app()
    print("=" * 60)
    print("  NLP Topic Modeling API Server")
    print("  Running on: http://localhost:5000")
    print("=" * 60)
    app.run(host="0.0.0.0", port=5000, debug=True)
