"""
Batch Car Price Prediction Script
Predicts prices for multiple cars at once
"""

import pandas as pd
import pickle
import numpy as np
import re
from datetime import datetime

print("="*80)
print("BATCH CAR PRICE PREDICTION")
print("="*80)
print()

# Load model and encoders
print("Loading model...")
with open('models/car_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('models/label_encoders.pkl', 'rb') as f:
    label_encoders = pickle.load(f)

with open('models/feature_columns.pkl', 'rb') as f:
    feature_columns = pickle.load(f)

print("✓ Model loaded successfully!")
print()

# Helper functions
def extract_number(value):
    if pd.isna(value):
        return np.nan
    match = re.search(r"\d+\.?\d*", str(value))
    if match:
        return float(match.group())
    return np.nan

def create_features(data):
    data = data.copy()
    data["brand"] = data["name"].str.split().str[0]
    current_year = datetime.now().year
    data["car_age"] = current_year - data["year"]
    data["car_age"] = data["car_age"].clip(lower=0)
    data["km_per_year"] = data["km_driven"] / data["car_age"].clip(lower=1)
    data["mileage_num"] = data["mileage"].apply(extract_number)
    data["engine_cc"] = data["engine"].apply(extract_number)
    data["max_power_bhp"] = data["max_power"].apply(extract_number)
    data["torque_num"] = data["torque"].apply(extract_number)
    
    def mileage_category(value):
        if pd.isna(value):
            return "Unknown"
        elif value < 15:
            return "Low"
        elif value < 20:
            return "Average"
        else:
            return "High"
    
    data["mileage_category"] = data["mileage_num"].apply(mileage_category)
    return data

# Sample cars to predict
cars_to_predict = pd.DataFrame({
    'name': [
        'Maruti Swift Dzire VDI',
        'Hyundai i20 Sportz Diesel',
        'Honda City 2017-2020 EXi',
        'Toyota Innova',
        'Ford Figo Diesel',
        'Mahindra KUV 100',
        'Tata Nexon',
        'Renault Duster',
        'Chevrolet Beat',
        'Volkswagen Polo'
    ],
    'year': [2015, 2016, 2014, 2013, 2015, 2017, 2018, 2015, 2014, 2016],
    'km_driven': [50000, 30000, 60000, 80000, 45000, 25000, 20000, 55000, 40000, 35000],
    'fuel': ['Diesel', 'Diesel', 'Petrol', 'Diesel', 'Diesel', 'Petrol', 'Diesel', 'Diesel', 'Petrol', 'Petrol'],
    'seller_type': ['Individual', 'Individual', 'Individual', 'Dealer', 'Individual', 'Individual', 'Individual', 'Individual', 'Individual', 'Individual'],
    'transmission': ['Manual', 'Manual', 'Manual', 'Manual', 'Manual', 'Manual', 'Manual', 'Manual', 'Manual', 'Manual'],
    'owner': ['First Owner', 'First Owner', 'Second Owner', 'First Owner', 'First Owner', 'First Owner', 'First Owner', 'Second Owner', 'Second Owner', 'First Owner'],
    'mileage': ['23.4 kmpl', '20.0 kmpl', '17.8 kmpl', '11.3 kmpl', '20.0 kmpl', '18.15 kmpl', '21.5 kmpl', '19.01 kmpl', '18.6 kmpl', '16.5 kmpl'],
    'engine': ['1248 CC', '1396 CC', '1497 CC', '2494 CC', '1399 CC', '1198 CC', '1497 CC', '1461 CC', '1199 CC', '1197 CC'],
    'max_power': ['74 bhp', '90 bhp', '100 bhp', '102 bhp', '68.1 bhp', '82 bhp', '110 bhp', '108.45 bhp', '79.3 bhp', '89 bhp'],
    'torque': ['190Nm@ 2000rpm', '220Nm@ 1750rpm', '134Nm@ 4800rpm', '200Nm@ 1800rpm', '160Nm@ 2000rpm', '115Nm@ 3500rpm', '260Nm@ 1500rpm', '248Nm@ 2250rpm', '114Nm@ 4000rpm', '153Nm@ 3850rpm'],
    'seats': [5, 5, 5, 7, 5, 5, 5, 5, 5, 5]
})

print("Predicting prices for", len(cars_to_predict), "cars...")
print()

# Apply feature engineering
cars_engineered = create_features(cars_to_predict)

# Encode categorical variables
for col in ['brand', 'fuel', 'seller_type', 'transmission', 'owner', 'mileage_category']:
    if col in label_encoders and col in cars_engineered.columns:
        cars_engineered[col] = label_encoders[col].transform(cars_engineered[col])

# Align features
cars_engineered = cars_engineered[feature_columns]

# Make predictions
predictions = model.predict(cars_engineered)

# Create results dataframe
results = pd.DataFrame({
    'Car': cars_to_predict['name'],
    'Year': cars_to_predict['year'],
    'Kilometers': cars_to_predict['km_driven'],
    'Power': cars_to_predict['max_power'],
    'Predicted_Price': predictions
})

# Format the output
print("="*80)
print("PREDICTION RESULTS")
print("="*80)
print()

for idx, row in results.iterrows():
    print(f"{idx + 1}. {row['Car']}")
    print(f"   Year: {row['Year']} | Km: {row['Kilometers']:,} | Power: {row['Power']}")
    print(f"   💰 Predicted Price: ₹ {row['Predicted_Price']:,.0f}")
    print()

# Summary statistics
print("="*80)
print("SUMMARY STATISTICS")
print("="*80)
print()
print(f"Total Cars Predicted: {len(results)}")
print(f"Average Predicted Price: ₹ {results['Predicted_Price'].mean():,.0f}")
print(f"Highest Price: ₹ {results['Predicted_Price'].max():,.0f}")
print(f"Lowest Price: ₹ {results['Predicted_Price'].min():,.0f}")
print(f"Price Range: ₹ {results['Predicted_Price'].max() - results['Predicted_Price'].min():,.0f}")
print()

# Sort by price
print("="*80)
print("RANKED BY PRICE (Highest to Lowest)")
print("="*80)
print()

results_sorted = results.sort_values('Predicted_Price', ascending=False)
for idx, row in results_sorted.iterrows():
    print(f"{results_sorted.index.get_loc(idx) + 1}. {row['Car']:40s} ₹ {row['Predicted_Price']:>10,.0f}")

print()
print("="*80)
print("Batch prediction completed successfully!")
print("="*80)

# Optional: Save to CSV
save_csv = input("\nSave results to CSV? (y/n): ").lower()
if save_csv == 'y':
    output_file = 'batch_predictions.csv'
    results.to_csv(output_file, index=False)
    print(f"✓ Results saved to: {output_file}")
else:
    print("Results not saved.")

print()
print("Thank you for using AutoValue-AI!")
