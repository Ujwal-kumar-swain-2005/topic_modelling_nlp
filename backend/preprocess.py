"""
NLP Preprocessing Pipeline for Topic Modeling.
Implements: lowercasing, punctuation/number removal, stopword removal,
tokenization, lemmatization, and short word filtering.
"""

import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

# Initialize lemmatizer and stopwords
_lemmatizer = WordNetLemmatizer()
_stop_words = set(stopwords.words("english"))

# Add additional domain-specific stopwords
_stop_words.update([
    "also", "would", "could", "may", "might", "shall", "must",
    "said", "one", "two", "three", "new", "like", "get", "make",
    "know", "use", "say", "go", "come", "take"
])


def preprocess_text(text: str) -> str:
    """
    Preprocess a single document through the full NLP pipeline.
    
    Steps:
        1. Lowercase the text
        2. Remove URLs
        3. Remove punctuation and numbers
        4. Tokenize
        5. Remove stopwords
        6. Lemmatize tokens
        7. Remove short words (< 3 characters)
    
    Args:
        text: Raw input text string
        
    Returns:
        Preprocessed text as a single string
    """
    if not isinstance(text, str) or not text.strip():
        return ""
    
    # Step 1: Lowercase
    text = text.lower()
    
    # Step 2: Remove URLs
    text = re.sub(r"http\S+|www\.\S+", "", text)
    
    # Step 3: Remove punctuation and numbers
    text = re.sub(r"[{}]".format(re.escape(string.punctuation)), " ", text)
    text = re.sub(r"\d+", " ", text)
    
    # Step 4: Tokenize
    tokens = word_tokenize(text)
    
    # Step 5-7: Remove stopwords, lemmatize, remove short words
    processed_tokens = []
    for token in tokens:
        if token not in _stop_words and len(token) >= 3:
            lemma = _lemmatizer.lemmatize(token)
            processed_tokens.append(lemma)
    
    return " ".join(processed_tokens)


def preprocess_corpus(texts: list) -> list:
    """
    Preprocess a list of documents.
    
    Args:
        texts: List of raw text strings
        
    Returns:
        List of preprocessed text strings
    """
    return [preprocess_text(text) for text in texts]
