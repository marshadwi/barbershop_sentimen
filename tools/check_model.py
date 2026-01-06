"""Small script to validate model & vectorizer paths and run a sample prediction.
Usage: python tools/check_model.py
"""
import os
from dotenv import load_dotenv
load_dotenv()
MODEL_PATH = os.getenv('MODEL_PATH')
VECT_PATH = os.getenv('VECT_PATH')

def main():
    import joblib, re
    from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

    print('MODEL_PATH=', MODEL_PATH)
    print('VECT_PATH=', VECT_PATH)
    if not (MODEL_PATH and VECT_PATH):
        print('Periksa .env: MODEL_PATH atau VECT_PATH belum di-set')
        return

    m = joblib.load(MODEL_PATH)
    v = joblib.load(VECT_PATH)
    print('Model & vectorizer loaded')

    def clean(text):
        text = (text or '').lower()
        text = re.sub(r'[^a-z\s]', '', text)
        factory = StemmerFactory()
        stemmer = factory.create_stemmer()
        return stemmer.stem(text)

    s = 'Pelayanan bagus, potong rapi'
    cs = clean(s)
    vec = v.transform([cs])
    pred = m.predict(vec)
    print('Sample:', s)
    print('Clean:', cs)
    print('Pred:', pred)

if __name__ == '__main__':
    main()
