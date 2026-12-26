import json
import re
from pathlib import Path
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

stemmer = PorterStemmer()

def preprocess(text):
    """Lowercase, tokenize, drop stop words and stem."""
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [stemmer.stem(t) for t in tokens if t not in ENGLISH_STOP_WORDS]

class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.json")):
        self.faqs = json.loads(Path(path).read_text(encoding="utf-8"))
        self.vectorizer = TfidfVectorizer(analyzer=preprocess)
        self.matrix = self.vectorizer.fit_transform([f["q"] for f in self.faqs])

    def answer(self, question, threshold=0.3):
        scores = cosine_similarity(self.vectorizer.transform([question]), self.matrix)[0]
        best = scores.argmax()
        if scores[best] < threshold:
            return "Sorry, I don't know that one. Try asking about orders, delivery, returns or payment."
        return self.faqs[best]["a"]
