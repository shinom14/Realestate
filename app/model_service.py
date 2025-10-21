import joblib
import pandas as pd
from flask import jsonify

class RoiForecastService:
    def __init__(self):
        self.purchase_model = None
        self.rental_model = None
        self.property_db = None
        self._load_artifacts()

    def _load_artifacts(self):
        try:
            self.purchase_model = joblib.load('model/purchase_price_forecaster.joblib')
            self.rental_model = joblib.load('model/rental_price_forecaster.joblib')
            self.property_db = pd.read_csv('mumbai_properties_master_dataset.csv')
            print("INFO: All models and property database loaded successfully.")
        except FileNotFoundError as e:
            print(f"ERROR: Could not load artifacts. Run main.py to train models. Details: {e}")

    def calculate_roi_and_recommend(self, investment_amount, locality, horizon_years):
        if not all([self.purchase_model, self.rental_model, self.property_db is not None]):
            return jsonify({"error": "Service is not ready. Models or data missing."}), 503

        min_price = investment_amount * 0.85
        max_price = investment_amount * 1.15
        candidates = self.property_db[
            (self.property_db['locality'] == locality) &
            (self.property_db['current_purchase_price'].between(min_price, max_price))
        ].copy()

        if candidates.empty:
            return jsonify({"recommendations": [], "message": "No properties found in your budget for this locality. Try a different locality or budget."}), 200

        # Dynamically predict for each candidate using the user's time horizon
        purchase_features = candidates[['current_purchase_price', 'planned_metro_proximity_km', 'new_infra_score', 'market_trend_factor', 'locality']]
        purchase_features['investment_horizon_years'] = horizon_years
        
        rental_features = candidates[['current_rental_price', 'planned_metro_proximity_km', 'new_infra_score', 'market_trend_factor', 'locality']]
        rental_features['investment_horizon_years'] = horizon_years

        predicted_purchase_prices = self.purchase_model.predict(purchase_features)
        predicted_rental_prices = self.rental_model.predict(rental_features)

        candidates['future_resale_value'] = predicted_purchase_prices.astype(int)
        candidates['predicted_avg_monthly_rent'] = predicted_rental_prices.astype(int)

        # Calculate comprehensive ROI for each property
        candidates['capital_gain'] = candidates['future_resale_value'] - candidates['current_purchase_price']
        candidates['total_rental_income'] = candidates['predicted_avg_monthly_rent'] * 12 * horizon_years
        candidates['total_return_on_investment'] = candidates['capital_gain'] + candidates['total_rental_income']
        candidates['roi_percent'] = (candidates['total_return_on_investment'] / candidates['current_purchase_price']) * 100
        
        # Sort and select top 5 recommendations
        recommendations = candidates.sort_values(by='roi_percent', ascending=False).head(5)
        
        return jsonify({"recommendations": recommendations.to_dict(orient='records')}), 200

# --- THIS IS THE FIX ---
# Create a single, shared instance with the correct name that routes.py expects.
roi_service = RoiForecastService()