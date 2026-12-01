
import pandas as pd
import numpy as np
import re
import joblib

from pathlib import Path
from datetime import datetime

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "cars.csv"
MODEL_DIR = ROOT / "models"


# Extract numbers from values like "1248 CC" or "74 bhp"
def extract_number(value):
    if pd.isna(value):
        return np.nan

    match = re.search(r"\d+\.?\d*", str(value))

    return float(match.group()) if match else np.nan


# Feature engineering
def create_features(df):
    df = df.copy()

    # Extract brand
    df["brand"] = (
        df["name"].fillna("Unknown").str.split().str[0]
    )

    # Convert numeric columns
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["km_driven"] = pd.to_numeric(
        df["km_driven"], errors="coerce"
    )

    # Calculate car age
    current_year = datetime.now().year
    df["car_age"] = current_year - df["year"]
    df["car_age"] = df["car_age"].clip(lower=0)

    # Calculate average kilometres driven per year
    df["km_per_year"] = (
        df["km_driven"] / df["car_age"].clip(lower=1)
    )

    # Extract numeric values
    for source, target in [
        ("mileage", "mileage_num"),
        ("engine", "engine_cc"),
        ("max_power", "max_power_bhp"),
        ("seats", "seats_num")
    ]:
        if source in df.columns:
            df[target] = df[source].apply(extract_number)
        else:
            df[target] = np.nan

    # Mileage category
    def mileage_category(value):
        if pd.isna(value):
            return "Unknown"
        if value < 15:
            return "Low"
        if value < 20:
            return "Average"
        return "High"

    df["mileage_category"] = (
        df["mileage_num"].apply(mileage_category)
    )

    # Handle missing categorical values
    for col in ["fuel", "seller_type", "transmission", "owner"]:
        if col not in df.columns:
            df[col] = "Unknown"

        df[col] = df[col].fillna("Unknown").astype(str)

    return df


def main():

    print("Loading dataset...")

    df = pd.read_csv(DATA_PATH)

    print("Original dataset:", df.shape)

    # Check important columns
    required = ["name", "year", "km_driven", "selling_price"]

    for col in required:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    print("Creating features...")

    df = create_features(df)

    # Clean target and required values
    df["selling_price"] = pd.to_numeric(
        df["selling_price"], errors="coerce"
    )

    df = df.dropna(
        subset=["year", "km_driven", "selling_price"]
    )

    df = df[df["selling_price"] > 0]

    # Features used by the model
    numeric_features = [
        "year",
        "car_age",
        "km_driven",
        "km_per_year",
        "mileage_num",
        "engine_cc",
        "max_power_bhp",
        "seats_num"
    ]

    categorical_features = [
        "brand",
        "fuel",
        "seller_type",
        "transmission",
        "owner",
        "mileage_category"
    ]

    X = df[numeric_features + categorical_features]
    y = df["selling_price"]

    print("Final dataset:", X.shape)

    # Split the dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Numeric preprocessing
    numeric_transformer = SimpleImputer(
        strategy="median"
    )

    # Categorical preprocessing
    categorical_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    # Combine preprocessing
    preprocessor = ColumnTransformer([
        ("numeric", numeric_transformer, numeric_features),
        ("categorical", categorical_transformer, categorical_features)
    ])

    # Complete machine learning pipeline
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        ))
    ])

    print("Training model...")

    model.fit(X_train, y_train)

    # Predictions
    predictions = model.predict(X_test)

    # Evaluation
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    print("\nMODEL PERFORMANCE")
    print("-------------------------")
    print(f"MAE:  ₹{mae:,.2f}")
    print(f"RMSE: ₹{rmse:,.2f}")
    print(f"R2 Score: {r2:.4f}")

    # Save complete pipeline
    MODEL_DIR.mkdir(exist_ok=True)

    model_path = MODEL_DIR / "car_price_pipeline.pkl"

    joblib.dump(model, model_path)

    print("\nModel saved successfully!")
    print("Location:", model_path)


if __name__ == "__main__":
    main()
