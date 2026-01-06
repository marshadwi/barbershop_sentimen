import os
import re
import joblib
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

from .models import Analysis, db


_MODEL = None
_VECT = None


def load_model():
    global _MODEL, _VECT
    if _MODEL is None or _VECT is None:
        model_path = os.getenv('MODEL_PATH', 'model_sentimen_barber.pkl')
        vect_path = os.getenv('VECT_PATH', 'tfidf_vectorizer.pkl')
        try:
            _MODEL = joblib.load(model_path)
            _VECT = joblib.load(vect_path)
        except Exception:
            _MODEL = None
            _VECT = None


def prapemrosesan(text):
    text = (text or '').lower()
    text = re.sub(r'[^a-z\s]', '', text)
    factory = StemmerFactory()
    stemmer = factory.create_stemmer()
    return stemmer.stem(text)


def predict_text(review):
    """Kembalikan tuple (label_text, clean_text)."""
    load_model()
    clean = prapemrosesan(review)
    if _MODEL is None or _VECT is None:
        # fallback sederhana jika model tidak ada
        return ('UNKNOWN', clean)

    vec = _VECT.transform([clean])
    pred = _MODEL.predict(vec)
    label = 'POSITIF' if pred[0] == 1 else 'NEGATIF'
    return (label, clean)


def save_result(review, clean_review, sentiment):
    a = Analysis(review=review, clean_review=clean_review, sentiment=sentiment)
    db.session.add(a)
    db.session.commit()
    return a
