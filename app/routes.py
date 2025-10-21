from flask import Blueprint, request, jsonify
from .model_service import roi_service

api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

@api_bp.route('/calculate-roi', methods=['POST'])
def calculate_roi_endpoint():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400
    
    try:
        amount = int(data['investment_amount'])
        locality = str(data['locality'])
        horizon = int(data['horizon_years'])
    except (KeyError, ValueError):
        return jsonify({"error": "Invalid or missing keys in payload. Required: investment_amount, locality, horizon_years"}), 400

    return roi_service.calculate_roi_and_recommend(amount, locality, horizon)