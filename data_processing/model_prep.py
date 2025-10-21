import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import GradientBoostingRegressor

def load_and_prepare_data(file_path):
    """Loads data and prepares feature sets for both purchase and rental models."""
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"ERROR: Dataset not found at '{file_path}'. Please run 'fetch_and_create_dataset.py' first.")
        return None

    # --- Feature Engineering for Training ---
    HORIZON = 5 # Train on a simulated 5-year horizon to learn growth patterns
    df['investment_horizon_years'] = HORIZON
    
    df['future_purchase_price'] = df['current_purchase_price'] * (df['market_trend_factor'] ** HORIZON) * (1 + (df['new_infra_score'] / 50)) / (1 + (df['planned_metro_proximity_km'] / 20))
    df['future_purchase_price'] *= (1 + np.random.normal(0, 0.05, len(df)))
    df['future_purchase_price'] = df['future_purchase_price'].astype(int)

    df['future_rental_price'] = df['current_rental_price'] * (df['market_trend_factor'] ** HORIZON) * (1 + (df['new_infra_score'] / 40))
    df['future_rental_price'] *= (1 + np.random.normal(0, 0.05, len(df)))
    df['future_rental_price'] = df['future_rental_price'].astype(int)

    purchase_features = ['current_purchase_price', 'planned_metro_proximity_km', 'new_infra_score', 'market_trend_factor', 'locality', 'investment_horizon_years']
    rental_features = ['current_rental_price', 'planned_metro_proximity_km', 'new_infra_score', 'market_trend_factor', 'locality', 'investment_horizon_years']
    
    X_purchase, y_purchase = df[purchase_features], df['future_purchase_price']
    X_rental, y_rental = df[rental_features], df['future_rental_price']
    
    X_train_p, X_test_p, y_train_p, y_test_p = train_test_split(X_purchase, y_purchase, test_size=0.2, random_state=42)
    X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(X_rental, y_rental, test_size=0.2, random_state=42)
    
    return {
        "X_train_purchase": X_train_p, "X_test_purchase": X_test_p, "y_train_purchase": y_train_p, "y_test_purchase": y_test_p,
        "X_train_rental": X_train_r, "X_test_rental": X_test_r, "y_train_rental": y_train_r, "y_test_rental": y_test_r
    }

def _create_base_pipeline(features):
    """Helper function to create a base preprocessing and model pipeline."""
    numerical_features = [f for f in features if f != 'locality']
    preprocessor = ColumnTransformer(transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['locality'])
    ])
    return Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', GradientBoostingRegressor(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42))
    ])

def create_and_train_purchase_price_model(X_train, y_train):
    pipeline = _create_base_pipeline(X_train.columns)
    pipeline.fit(X_train, y_train)
    return pipeline

def create_and_train_rental_price_model(X_train, y_train):
    pipeline = _create_base_pipeline(X_train.columns)
    pipeline.fit(X_train, y_train)
    return pipeline