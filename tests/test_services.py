import os
import pytest

from app import create_app


def test_prapemrosesan_and_predict_monkeypatch(mocker):
    """Test predict_text with mocked joblib and vectorizer/model."""
    # buat dummy model yang mengembalikan 1
    class DummyModel:
        def predict(self, X):
            return [1]

    class DummyVect:
        def transform(self, texts):
            # return anything with .shape to mimic sparse matrix
            return texts

    # patch joblib.load to return our dummy objects
    mocker.patch('app.services.joblib.load', side_effect=[DummyModel(), DummyVect()])

    from app.services import predict_text

    label, clean = predict_text('Pelayanan bagus')
    assert label == 'POSITIF'
    assert isinstance(clean, str)
