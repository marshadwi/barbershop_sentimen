from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Analysis(db.Model):
    __tablename__ = 'analyses'
    id = db.Column(db.Integer, primary_key=True)
    review = db.Column(db.Text, nullable=False)
    clean_review = db.Column(db.Text, nullable=False)
    sentiment = db.Column(db.String(16), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'review': self.review,
            'clean_review': self.clean_review,
            'sentiment': self.sentiment,
            'created_at': self.created_at.isoformat()
        }
