from flask import Blueprint, render_template, request, jsonify

from .services import predict_text, save_result
from .models import Analysis

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    return render_template('index.html')


@main_bp.route('/predict', methods=['POST'])
def predict():
    data = request.get_json() or {}
    # support form field 'review' too
    review = data.get('review') or request.form.get('review') or ''
    if not review:
        return jsonify({'error': 'Input teks kosong'}), 400

    sentiment, clean = predict_text(review)

    # simpan ke database (jika tersedia)
    try:
        a = save_result(review, clean, sentiment)
        record = a.to_dict()
    except Exception:
        record = None

    return jsonify({'status': 'success', 'review': review, 'sentiment': sentiment, 'record': record})


@main_bp.route('/history', methods=['GET'])
def history():
    items = Analysis.query.order_by(Analysis.created_at.desc()).limit(50).all()
    return jsonify([i.to_dict() for i in items])
