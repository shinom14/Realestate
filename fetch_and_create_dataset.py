import pandas as pd
import numpy as np

OUTPUT_CSV_PATH = 'mumbai_properties_master_dataset.csv'
NUM_PROPERTIES_PER_LOCALITY = 200

def generate_master_dataset():
    """
    Simulates fetching rich data from a source like 99acres for a wide range of
    Mumbai & Navi Mumbai localities, including future growth factors.
    """
    print("Generating a comprehensive master dataset for Mumbai & Navi Mumbai...")

    # Expanded localities with plausible base values and market trends
    localities = {
        # South Mumbai
        'Colaba': {'base_purchase': 60000000, 'base_rent': 150000, 'trend': 1.05},
        'Malabar Hill': {'base_purchase': 100000000, 'base_rent': 250000, 'trend': 1.06},
        'Worli': {'base_purchase': 50000000, 'base_rent': 130000, 'trend': 1.07},
        # Western Suburbs
        'Bandra': {'base_purchase': 30000000, 'base_rent': 90000, 'trend': 1.08},
        'Juhu': {'base_purchase': 40000000, 'base_rent': 120000, 'trend': 1.09},
        'Andheri': {'base_purchase': 12000000, 'base_rent': 40000, 'trend': 1.07},
        'Goregaon': {'base_purchase': 11000000, 'base_rent': 35000, 'trend': 1.06},
        'Malad': {'base_purchase': 10000000, 'base_rent': 30000, 'trend': 1.05},
        'Borivali': {'base_purchase': 9000000, 'base_rent': 28000, 'trend': 1.04},
        # Central Suburbs
        'Dadar': {'base_purchase': 25000000, 'base_rent': 70000, 'trend': 1.06},
        'Chembur': {'base_purchase': 15000000, 'base_rent': 45000, 'trend': 1.05},
        'Ghatkopar': {'base_purchase': 13000000, 'base_rent': 40000, 'trend': 1.04},
        'Thane': {'base_purchase': 8000000, 'base_rent': 25000, 'trend': 1.08}, # High growth
        # Harbour Line
        'Panvel': {'base_purchase': 5000000, 'base_rent': 15000, 'trend': 1.10}, # Airport effect
        'Vashi': {'base_purchase': 10000000, 'base_rent': 30000, 'trend': 1.07},
        'Seawoods': {'base_purchase': 12000000, 'base_rent': 35000, 'trend': 1.08},
        # Navi Mumbai
        'Kharghar': {'base_purchase': 7000000, 'base_rent': 20000, 'trend': 1.09},
        'Ulwe': {'base_purchase': 6000000, 'base_rent': 18000, 'trend': 1.12}, # Highest growth
        'Airoli': {'base_purchase': 8000000, 'base_rent': 25000, 'trend': 1.07},
    }
    
    building_prefixes = ['Skyline', 'Oceanic', 'Greenwood', 'Crystal', 'Orchid', 'Regal', 'Palm', 'Coral']
    building_suffixes = ['Towers', 'Residency', 'Apartments', 'Complex', 'Heights', 'Plaza', 'View', 'Gardens']
    
    all_properties = []
    for loc, info in localities.items():
        for _ in range(NUM_PROPERTIES_PER_LOCALITY):
            current_purchase = int(np.random.normal(info['base_purchase'], 0.15 * info['base_purchase']))
            current_rent = int(np.random.normal(info['base_rent'], 0.15 * info['base_rent']))
            
            metro_prox_km = round(np.random.uniform(0.5, 10.0) / info['trend'], 1) # Better areas have better infra
            infra_score = round(np.random.uniform(3, 9) + (1 / metro_prox_km) + (info['trend'] - 1)*10, 1)
            
            all_properties.append({
                "building_name": f"{np.random.choice(building_prefixes)} {np.random.choice(building_suffixes)}",
                "flat_number": f"{np.random.randint(1, 40)}{'0'}{np.random.randint(1, 8)}",
                "locality": loc,
                "current_purchase_price": current_purchase,
                "current_rental_price": current_rent,
                "planned_metro_proximity_km": metro_prox_km,
                "new_infra_score": infra_score,
                "market_trend_factor": info['trend']
            })

    df = pd.DataFrame(all_properties)
    df.to_csv(OUTPUT_CSV_PATH, index=False)
    print(f"Successfully created master dataset with {len(df)} properties at '{OUTPUT_CSV_PATH}'")

if __name__ == '__main__':
    generate_master_dataset()