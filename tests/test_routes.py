import pytest

from app import create_app


@pytest.fixture
def client(monkeypatch):
    # monkeypatch model loading to avoid heavy artifacts
    class DummyModel:
        def predict(self, X):
            return [1]

    class DummyVect:
        def transform(self, texts):
            return texts

    import app.services as services
    monkeypatch.setattr(services, '_MODEL', DummyModel())
    monkeypatch.setattr(services, '_VECT', DummyVect())

    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            # create tables
            from app.models import db
            db.create_all()
        yield client


def test_predict_route(client):
    res = client.post('/predict', json={'review': 'Bagus'} )
    assert res.status_code == 200
    j = res.get_json()
    assert j['status'] == 'success'
    assert j['sentiment'] == 'POSITIF'
