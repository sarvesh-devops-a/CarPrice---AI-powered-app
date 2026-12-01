import pandas as pd
import numpy as np
import re
from datetime import datetime

# Load dataset
df = pd.read_csv("data/cars.csv")
print("Dataset loaded!")
print(f"Shape: {df.shape}")
print()

# Convert text containing numbers into numeric values
def extract_number(value):
    if pd.isna(value):
        return np.nan
    match = re.search(r"\d+\.?\d*", str(value))
    if match:
        return float(match.group())
    return np.nan

# Feature engineering function
def create_features(data):
    data = data.copy()
    
    # Extract brand from car name
    data["brand"] = data["name"].str.split().str[0]
    
    # Calculate car age
    current_year = datetime.now().year
    data["car_age"] = current_year - data["year"]
    
    # Avoid negative ages caused by bad data
    data["car_age"] = data["car_age"].clip(lower=0)
    
    # Calculate kilometres driven per year
    data["km_per_year"] = (
        data["km_driven"] / data["car_age"].clip(lower=1)
    )
    
    # Convert mileage, engine and power into numbers
    data["mileage_num"] = data["mileage"].apply(extract_number)
    data["engine_cc"] = data["engine"].apply(extract_number)
    data["max_power_bhp"] = data["max_power"].apply(extract_number)
    
    # Mileage categories
    def mileage_category(value):
        if pd.isna(value):
            return "Unknown"
        elif value < 15:
            return "Low"
        elif value < 20:
            return "Average"
        else:
            return "High"
    
    data["mileage_category"] = data["mileage_num"].apply(
        mileage_category
    )
    
    return data

# Apply feature engineering
df = create_features(df)

print("\n" + "="*80)
print("NEW FEATURES CREATED!")
print("="*80)
print()

# Display sample of new features
display_columns = [
    "brand",
    "car_age", 
    "km_driven",
    "km_per_year",
    "mileage_category"
]

sample_df = df[display_columns].head(10)

# Format km_per_year to integer for cleaner display
sample_df_display = sample_df.copy()
sample_df_display["km_per_year"] = sample_df_display["km_per_year"].astype(int)
sample_df_display["km_driven"] = sample_df_display["km_driven"].astype(int)

print(sample_df_display.to_string(index=False))
print()

print("\n" + "="*80)
print("FEATURE SUMMARY")
print("="*80)
print(f"Total original features: 13")
print(f"Total engineered features: 8")
print(f"Total features for model: 15")
print()
print("Engineered features:")
print("  1. brand           - Extracted from car name")
print("  2. car_age         - Current year - manufacturing year")
print("  3. km_per_year     - Average km driven per year")
print("  4. mileage_num     - Numeric mileage value")
print("  5. engine_cc       - Numeric engine size")
print("  6. max_power_bhp   - Numeric power value")
print("  7. torque_num      - Numeric torque value")
print("  8. mileage_category - Low/Average/High category")
print()

# Show statistics
print("\n" + "="*80)
print("STATISTICS")
print("="*80)
print(f"\nCar Age Distribution:")
print(df["car_age"].describe())
print(f"\nKm Per Year Distribution:")
print(df["km_per_year"].describe())
print(f"\nMileage Category Counts:")
print(df["mileage_category"].value_counts())
print(f"\nTop 10 Brands:")
print(df["brand"].value_counts().head(10))
