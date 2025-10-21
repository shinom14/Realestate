import os
from joblib import dump
from data_processing.model_prep import (
    load_and_prepare_data,
    create_and_train_purchase_price_model,
    create_and_train_rental_price_model
)

# --- Constants ---
DATA_PATH = 'mumbai_properties_master_dataset.csv'
MODEL_DIR = 'model'
PURCHASE_MODEL_FILE = os.path.join(MODEL_DIR, 'purchase_price_forecaster.joblib')
RENTAL_MODEL_FILE = os.path.join(MODEL_DIR, 'rental_price_forecaster.joblib')

if __name__ == '__main__':
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    print("--- Starting ML Workflow: Training Both Forecasting Models ---")

    data_dict = load_and_prepare_data(DATA_PATH)
    
    if data_dict:
        # --- Train and Save Purchase Price Forecasting Model ---
        print("\n--- Task 1: Purchase Price Forecasting ---")
        purchase_pipeline = create_and_train_purchase_price_model(data_dict['X_train_purchase'], data_dict['y_train_purchase'])
        purchase_score = purchase_pipeline.score(data_dict['X_test_purchase'], data_dict['y_test_purchase'])
        print(f"Purchase Price Model R-squared Score: {purchase_score:.4f}")
        dump(purchase_pipeline, PURCHASE_MODEL_FILE)
        print(f"Purchase price model saved to: {PURCHASE_MODEL_FILE}")

        # --- Train and Save Rental Price Forecasting Model ---
        print("\n--- Task 2: Rental Price Forecasting ---")
        rental_pipeline = create_and_train_rental_price_model(data_dict['X_train_rental'], data_dict['y_train_rental'])
        rental_score = rental_pipeline.score(data_dict['X_test_rental'], data_dict['y_test_rental'])
        print(f"Rental Price Model R-squared Score: {rental_score:.4f}")
        dump(rental_pipeline, RENTAL_MODEL_FILE)
        print(f"Rental price model saved to: {RENTAL_MODEL_FILE}")

        print("\n--- ML workflow completed successfully. ---")
    else:
        print("\n--- ML workflow failed. Could not load data. ---")