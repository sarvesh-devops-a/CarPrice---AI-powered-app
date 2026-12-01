import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import pickle
import os
import re
from datetime import datetime

def load_data(filepath):
    """Load the car dataset"""
    return pd.read_csv(filepath)

def extract_number(value):
    """Extract numeric value from text"""
    if pd.isna(value):
        return np.nan
    match = re.search(r"\d+\.?\d*", str(value))
    if match:
        return float(match.group())
    return np.nan

def create_features(data):
    """Create engineered features"""
    data = data.copy()
    
    # Extract brand from car name
    data["brand"] = data["name"].str.split().str[0]
    
    # Calculate car age
    current_year = datetime.now().year
    data["car_age"] = current_year - data["year"]
    
    # Avoid negative ages caused by bad data
    data["car_age"] = data["car_age"].clip(lower=0)
    
    # Calculate kilometres driven per year
    data["km_per_year"] = data["km_driven"] / data["car_age"].clip(lower=1)
    
    # Convert mileage, engine and power into numbers
    data["mileage_num"] = data["mileage"].apply(extract_number)
    data["engine_cc"] = data["engine"].apply(extract_number)
    data["max_power_bhp"] = data["max_power"].apply(extract_number)
    data["torque_num"] = data["torque"].apply(extract_number)
    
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
    
    data["mileage_category"] = data["mileage_num"].apply(mileage_category)
    
    return data

def preprocess_data(df):
    """Preprocess the data for training"""
    # Create a copy to avoid modifying original
    data = df.copy()
    
    # Apply feature engineering
    print("Creating engineered features...")
    data = create_features(data)
    
    # Seats: convert to numeric
    if 'seats' in data.columns:
        data['seats'] = pd.to_numeric(data['seats'], errors='coerce')
    
    # Drop rows with missing values in critical columns
    critical_cols = ['year', 'km_driven', 'selling_price']
    data = data.dropna(subset=critical_cols)
    
    # Fill missing values in numeric columns with median
    numeric_cols = ['mileage_num', 'engine_cc', 'max_power_bhp', 'torque_num', 'seats', 'car_age', 'km_per_year']
    for col in numeric_cols:
        if col in data.columns:
            data[col] = data[col].fillna(data[col].median())
    
    # Encode categorical variables
    label_encoders = {}
    categorical_columns = ['brand', 'fuel', 'seller_type', 'transmission', 'owner', 'mileage_category']
    
    for col in categorical_columns:
        if col in data.columns:
            le = LabelEncoder()
            data[col] = le.fit_transform(data[col].astype(str))
            label_encoders[col] = le
    
    # Select final features for model
    feature_columns = [
        'brand', 'year', 'km_driven', 'fuel', 'seller_type', 
        'transmission', 'owner', 'mileage_num', 'engine_cc', 
        'max_power_bhp', 'torque_num', 'seats', 'car_age', 
        'km_per_year', 'mileage_category'
    ]
    
    # Keep only the columns that exist
    feature_columns = [col for col in feature_columns if col in data.columns]
    
    # Create final dataset with selected features + target
    final_data = data[feature_columns + ['selling_price']].copy()
    
    return final_data, label_encoders

def train_model(X_train, y_train):
    """Train the Random Forest model"""
    model = RandomForestRegressor(
        n_estimators=200, 
        random_state=42,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    return model

def main():
    # Load data
    print("Loading data...")
    df = load_data('data/cars.csv')
    
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Columns: {df.columns.tolist()}")
    
    # Preprocess data
    print("\nPreprocessing data...")
    data, label_encoders = preprocess_data(df)
    
    print(f"\nEngineered features:")
    print(f"Total features: {data.shape[1] - 1}")  # -1 for target column
    print(f"Feature columns: {[col for col in data.columns if col != 'selling_price']}")
    
    # Split features and target
    X = data.drop('selling_price', axis=1)
    y = data['selling_price']
    
    print(f"\nFinal dataset: {X.shape[0]} rows, {X.shape[1]} features")
    
    # Split train and test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    print("\nTraining model...")
    model = train_model(X_train, y_train)
    
    # Evaluate
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"\nModel Performance:")
    print(f"Train R² Score: {train_score:.4f}")
    print(f"Test R² Score: {test_score:.4f}")
    
    print(f"\nTop 10 Most Important Features:")
    print(feature_importance.head(10).to_string(index=False))
    
    # Save model, encoders, and feature list
    os.makedirs('models', exist_ok=True)
    
    with open('models/car_price_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    with open('models/label_encoders.pkl', 'wb') as f:
        pickle.dump(label_encoders, f)
    
    # Save feature columns for prediction consistency
    with open('models/feature_columns.pkl', 'wb') as f:
        pickle.dump(X.columns.tolist(), f)
    
    print("\nModel saved successfully to 'models/' directory!")
    print("Files created:")
    print("  - models/car_price_model.pkl")
    print("  - models/label_encoders.pkl")
    print("  - models/feature_columns.pkl")

if __name__ == "__main__":
    main()