import streamlit as st
import pandas as pd
import pickle
import numpy as np
import joblib
import plotly.express as px
from datetime import datetime
import re

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AutoValue AI",
    page_icon="🚗",
    layout="wide"
)

# -----------------------------
# CUSTOM DESIGN
# -----------------------------
st.markdown("""
<style>

.stApp {
    background-color: #0e1117;
    color: #f0f2f6;
}

[data-testid="stMetric"] {
    background-color: #1a202c;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #2d3748;
}

div.stButton > button {
    background-color: #b5f36b;
    color: #111827;
    border-radius: 8px;
    font-weight: bold;
    height: 48px;
    border: none;
}

div.stButton > button:hover {
    background-color: #a2e052;
    color: black;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# LOAD MODEL & DATA
# -----------------------------
@st.cache_resource
def load_model():
    with open('models/car_price_model.pkl', 'rb') as f:
        model = pickle.load(f)
    
    with open('models/label_encoders.pkl', 'rb') as f:
        label_encoders = pickle.load(f)
    
    with open('models/feature_columns.pkl', 'rb') as f:
        feature_columns = pickle.load(f)
    
    return model, label_encoders, feature_columns 


@st.cache_data
def load_data():

    return pd.read_csv("data/cars.csv")


model, label_encoders, feature_columns = load_model()
df = load_data()


# -----------------------------
# HELPERS
# -----------------------------
def extract_number(value):

    if pd.isna(value):
        return np.nan

    match = re.search(r"\d+\.?\d*", str(value))

    if match:
        return float(match.group())

    return np.nan


def make_mileage_category(value):

    if pd.isna(value):
        return "Unknown"

    if value < 15:
        return "Low"

    if value < 20:
        return "Average"

    return "High"


def format_rupees(value):

    return "₹{:,.0f}".format(value)


# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🚗 AutoValue AI")

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Price Predictor", "Deal Advisor"]
)

st.sidebar.caption(
    "Machine learning powered used-car valuation"
)


# -----------------------------
# OVERVIEW
# -----------------------------
if page == "Overview":

    st.title("AutoValue AI")
    st.subheader("Used Car Market Intelligence")

    st.write(
        "Estimate used-car values using machine learning "
        "and explore vehicle-market patterns."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Cars in Dataset", f"{len(df):,}")

    col2.metric(
        "Average Price",
        format_rupees(df["selling_price"].mean())
    )

    col3.metric(
        "Brands Available",
        df["name"].str.split().str[0].nunique()
    )

    st.divider()

    st.subheader("Price Distribution")

    fig = px.histogram(
        df,
        x="selling_price",
        nbins=40,
        title="Distribution of Used-Car Prices"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Average Price by Fuel Type")

    fuel_prices = (
        df.groupby("fuel")["selling_price"]
        .mean()
        .reset_index()
    )

    fig2 = px.bar(
        fuel_prices,
        x="fuel",
        y="selling_price",
        color="fuel",
        title="Average Price by Fuel"
    )

    st.plotly_chart(fig2, use_container_width=True)


# -----------------------------
# PRICE PREDICTOR
# -----------------------------
elif page == "Price Predictor":

    st.title("🔍 Car Price Predictor")

    st.write(
        "Enter the specifications of your vehicle "
        "to estimate its resale value."
    )

    # Input fields
    col1, col2 = st.columns(2)

    brands = sorted(
        df["name"].str.split().str[0].dropna().unique()
    )

    fuel_options = sorted(df["fuel"].dropna().unique())

    transmission_options = sorted(
        df["transmission"].dropna().unique()
    )

    owner_options = sorted(
        df["owner"].dropna().unique()
    )

    seller_options = sorted(
        df["seller_type"].dropna().unique()
    )

    with col1:

        brand = st.selectbox("Brand", brands)

        year = st.slider(
            "Manufacturing Year",
            min_value=1995,
            max_value=datetime.now().year,
            value=2018
        )

        km_driven = st.number_input(
            "Kilometres Driven",
            min_value=0,
            value=50000,
            step=1000
        )

        fuel = st.selectbox("Fuel Type", fuel_options)

        transmission = st.selectbox(
            "Transmission",
            transmission_options
        )

    with col2:

        owner = st.selectbox("Ownership", owner_options)

        seller_type = st.selectbox(
            "Seller Type",
            seller_options
        )

        mileage = st.number_input(
            "Mileage (km/l)",
            min_value=0.0,
            value=18.0
        )

        engine_cc = st.number_input(
            "Engine Capacity (CC)",
            min_value=0.0,
            value=1200.0
        )

        max_power = st.number_input(
            "Maximum Power (BHP)",
            min_value=0.0,
            value=80.0
        )

        torque = st.number_input(
            "Torque (Nm)",
            min_value=0.0,
            value=150.0
        )

        seats = st.number_input(
            "Number of Seats",
            min_value=1,
            value=5
        )

    # Predict
    if st.button("Estimate Car Value", use_container_width=True):

        current_year = datetime.now().year
        car_age = current_year - year
        km_per_year = km_driven / max(car_age, 1)
        mileage_category = make_mileage_category(mileage)

        # Create input dataframe
        input_data = pd.DataFrame([{
            "brand": brand,
            "year": year,
            "km_driven": km_driven,
            "fuel": fuel,
            "seller_type": seller_type,
            "transmission": transmission,
            "owner": owner,
            "mileage_num": mileage,
            "engine_cc": engine_cc,
            "max_power_bhp": max_power,
            "torque_num": torque,
            "seats": seats,
            "car_age": car_age,
            "km_per_year": km_per_year,
            "mileage_category": mileage_category
        }])

        # Encode categorical variables using the saved encoders
        try:
            for col in ['brand', 'fuel', 'seller_type', 'transmission', 'owner', 'mileage_category']:
                if col in label_encoders and col in input_data.columns:
                    input_data[col] = label_encoders[col].transform(input_data[col])
            
            # Ensure feature order matches training
            input_data = input_data[feature_columns]
            
            # Make prediction
            prediction = model.predict(input_data)[0]
            st.session_state["predicted_value"] = float(prediction)

            st.divider()
            st.success("Valuation generated!")

            st.metric(
                "Estimated Resale Price",
                format_rupees(prediction)
            )

            st.caption(
                "This is a machine-learning estimate, "
                "not a guaranteed market price."
            )
            
        except Exception as e:
            st.error(f"Error making prediction: {str(e)}")
            st.info("Please ensure all inputs match the training data categories.")


# -----------------------------
# DEAL ADVISOR
# -----------------------------
elif page == "Deal Advisor":

    st.title("💰 Smart Deal Advisor")

    st.write(
        "Compare the seller's asking price "
        "with the predicted market value."
    )

    st.info(
        "First calculate the estimated value in the "
        "Price Predictor section, then enter the estimate "
        "and seller's asking price here."
    )

    predicted_value = st.number_input(
    "Estimated value (₹)",
    min_value=0,
    value=int(st.session_state.get("predicted_value", 500000)),
    step=10000
)

    asking_price = st.number_input(
        "Seller asking price (₹)",
        min_value=0,
        value=550000,
        step=10000
    )

    if st.button("Analyze Deal", use_container_width=True):

        difference = asking_price - predicted_value

        percentage = (
            difference / predicted_value * 100
            if predicted_value > 0
            else 0
        )

        st.divider()

        st.metric(
            "Price Difference",
            format_rupees(abs(difference)),
            f"{percentage:+.1f}%"
        )

        if percentage < -10:

            st.success(
                "Potentially good deal! Asking price is "
                "significantly below the estimated value."
            )

        elif percentage <= 10:

            st.info(
                "Fair price! Asking price is reasonably "
                "close to the estimated value."
            )

        else:

            st.warning(
                "Potentially overpriced! Asking price is "
                "higher than the estimated value."
            )

        st.caption(
            "Deal assessment is based only on price. "
            "Inspect the car's condition, accident history, "
            "service records and documents before buying."
        )