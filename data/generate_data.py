import pandas as pd
import numpy as np
import os

# Set seed for reproducibility
np.random.seed(42)

def generate_proptech_data(num_samples=1000):
    print(f"Generating {num_samples} realistic property records...")
    
    # 1. Generate independent features
    square_footage = np.random.normal(1500, 500, num_samples).astype(int)
    square_footage = np.clip(square_footage, 500, 5000)  # Keep sizes realistic
    
    property_age = np.random.randint(1, 50, num_samples)
    
    # Location quality score from 1 (poor) to 10 (prime)
    location_score = np.random.randint(1, 11, num_samples)
    
    # 2. Generate target variables with realistic mathematical dependencies
    # Base maintenance cost + age penalty + size factor + random noise
    base_maintenance = 500
    maintenance_cost = (
        base_maintenance 
        + (property_age * 35) 
        + (square_footage * 0.40) 
        + np.random.normal(0, 150, num_samples)
    ).astype(int)
    maintenance_cost = np.clip(maintenance_cost, 200, None) # Minimum cost floor

    # Rental yield (%) affected positively by location, negatively by age + noise
    base_yield = 5.0
    rental_yield = (
        base_yield 
        + (location_score * 0.45) 
        - (property_age * 0.03) 
        + np.random.normal(0, 0.5, num_samples)
    )
    rental_yield = np.round(np.clip(rental_yield, 2.0, 12.0), 2)

    # 3. Compile into a DataFrame
    df = pd.DataFrame({
        'square_footage': square_footage,
        'property_age': property_age,
        'location_score': location_score,
        'maintenance_cost_usd': maintenance_cost,
        'rental_yield_percentage': rental_yield
    })
    
    # Ensure the output directory exists
    os.makedirs('data', exist_ok=True)
    
    # Save to CSV
    output_path = 'data/properties.csv'
    df.to_csv(output_path, index=False)
    print(f"Success! Dataset saved safely to: {output_path}")

if __name__ == "__main__":
    generate_proptech_data()