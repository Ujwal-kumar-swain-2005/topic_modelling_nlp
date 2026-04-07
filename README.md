# NLP Topic Modeling with Latent Semantic Analysis (LSA)

A comprehensive full-stack application for text topic extraction, visualizing document clusters, and interactively predicting topics. 

## 🧠 What is Latent Semantic Analysis?

LSA is a technique in Natural Language Processing (NLP) that explores relationships between a set of documents and the terms they contain by producing a set of concepts related to the documents and terms. 

**How it works here:**
1. Text documents undergo preprocessing (tokenization, stopword removal, lemmatization).
2. The documents are encoded into a high-dimensional TF-IDF (Term Frequency - Inverse Document Frequency) matrix representing word importances.
3. **Truncated Singular Value Decomposition (SVD)** is applied to reduce dimensions, identifying latent relationships (Topics).
4. For bonus depth, the system also trains a **Non-Negative Matrix Factorization (NMF)** model to compare topics. 
5. The extracted topics are visualized, and we run **KMeans Clustering** on the LSA outputs for document similarity projection via t-SNE.

---

## 🎨 Features
- **Intelligent Preprocessing**: Advanced NLTK pipeline with custom stopword heuristics.
- **Top-Tier Extractor**: Combines Truncated SVD, NMF, and KMeans for a unified perspective.
- **Dynamic Frontend Dashboard**: Built with React (Vite), featuring interactive Recharts.
- **Semantic Text Prediction**: Custom text analysis determines dominant topic structures instantly.
- **Similar Document Search**: Uses Cosine Similarity to find previously seen text snippets.
- **Built-in Dataset Generator**: Creates 12,000 synthetic news articles (so no offline downloads required).
- **Upload Functionality**: Supports adding your custom external CSV datasets.

---

## 🛠 Tech Stack

**Backend**
- **Python 3.12**
- **Flask & Flask-CORS** (REST APIs)
- **Scikit-Learn** (LSA, NMF, KMeans, Cosine Sim, TF-IDF, t-SNE)
- **NLTK** (Text Preprocessing)
- **Pandas & NumPy** (Data processing)

**Frontend**
- **React 18** (App Structure)
- **Vite** (Build Tool)
- **Axios** (API communication)
- **Recharts** (Visualizations)
- **CSS3** (Glassmorphism layout, theming, no UI frameworks attached)

---

## 🚀 Setup & Installation

### Option 1: Full Backend & Frontend Setup
The application demands two running services: Python for the computational heavy-lifting, and Node/Vite for serving the React assets.

#### 1. Setup the Backend
```bash
cd backend
python -m venv venv
# Activate venv: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
pip install -r requirements.txt

# (Optional) Generate the default synthetic 12K dataset
python generate_dataset.py

# Run the Flask Server
python app.py
```
*Backend will run at http://localhost:5000*

#### 2. Setup the Frontend
```bash
cd frontend
npm install

# Start the dev server
npm run dev
```
*Frontend will run at http://localhost:5173* (or similar)

---

## 🗂 Project Structure
```
NLP project/
├── backend/                  # Python API Layer
│   ├── app.py                # Flask entry point
│   ├── preprocess.py         # NLTK cleansing pipeline
│   ├── lsa_model.py          # Class handling SVD, NMF, KMeans and Cosine Similarity
│   ├── generate_dataset.py   # Populates synthetic news arrays
│   ├── models/               # Saving location for trained model `.pkl`
│   └── routes/               # API endpoint groupings
├── frontend/                 # React UI Layer
│   ├── src/
│   │   ├── components/       # Reusable layout fragments
│   │   ├── pages/            # 4 Core tabs: Dashboard, Viz, Predict, Browse
│   │   ├── index.css         # Vast global design system (Light/Dark mode tokens)
│   │   └── api.js            # Unified async fetch operations
│   └── package.json          
└── data/                     # Root folder holding `news_dataset.csv`
```

---

## 📚 API Endpoints

- `POST /train`: Invokes the LSA+NMF training pipeline across the dataset.
- `GET /topics`: Retrieve the weights matrix of resulting topic tags.
- `POST /predict`: Input raw text string, obtain dominant topic assignment and confidence ratio.
- `GET /documents`: Paginated extraction of seen documents with assigned topics.
- `GET /documents/tsne`: Retrieval of 2D X/Y mappings for the Scatter chart projection.
- `POST /upload`: Inject alternative root `.csv` documents. 

---

## 🧑‍💻 Architecture Highlights
- Uses explicit `Blueprint` structures inside Flask for segmented API controllers.
- Relies on React `Routes` encapsulating a unified `<App />` skeleton.
- Demonstrates state-of-the-art NLP operations without relying on opaque SaaS APIs.

---

> Created as a complete robust representation of Topic Modeling paradigms.
