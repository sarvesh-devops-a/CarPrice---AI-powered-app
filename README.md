# AutoValue-AI 🚗

An advanced machine learning application for predicting used car prices with sophisticated feature engineering using the CarDekho Vehicle Dataset.

## 🎯 Features

- **High-Accuracy Price Prediction** (96.98% R² Score)
- **Advanced Feature Engineering** (15 optimized features)
- **Interactive Streamlit Dashboard** with 3 pages:
  - Overview - Market statistics and analytics
  - Price Predictor - AI-powered valuation
  - Smart Deal Advisor - Compare asking vs predicted price
- **Real-time Predictions** (<1 second response time)
- **Data Visualization** with Plotly charts
- **Comprehensive Testing** (7/7 tests passing)

## 📊 Screenshots

### 1. Overview Page - Market Intelligence
![Overview Dashboard](screenshots/overview.png)
*Market statistics, price distribution, and fuel type analytics*

**Features:**
- Total cars in dataset: 8,128
- Average price display
- Brands available count
- Interactive price distribution histogram
- Fuel type comparison bar chart

---

### 2. Car Price Predictor - Main Feature
![Price Predictor](screenshots/predictor.png)
*Enter car specifications to get instant AI-powered price estimates*

**Input Fields:**
- **Left Column:** Brand, Year (1995-2026), Kilometers, Fuel Type, Transmission
- **Right Column:** Ownership, Seller Type, Mileage (km/l), Engine (CC), Power (BHP), Torque (Nm), Seats
- **Result:** Estimated resale price in Indian Rupees (₹)

**Example Prediction:**
- Brand: Ambassador
- Year: 2018
- Fuel: CNG
- Power: 80 BHP
- **Predicted Price: ₹ 609,964**

---

### 3. Smart Deal Advisor - Decision Support
![Deal Advisor](screenshots/deal_advisor.png)
*Compare seller's asking price with AI prediction to make informed decisions*

**Features:**
- Enter estimated value from predictor
- Enter seller's asking price
- Get instant deal analysis
- Color-coded recommendations:
  - 🟢 Green: Good deal (below estimate)
  - 🔵 Blue: Fair price (±10% of estimate)
  - 🟡 Yellow: Overpriced (above estimate)

**Example Analysis:**
- Estimated Value: ₹ 609,964
- Asking Price: ₹ 550,000
- **Result:** Good deal! 9.8% below estimated value

---

## 🤖 Machine Learning

**Algorithm:** Random Forest Regressor

**Model Performance:**
- **Train R² Score:** 98.90%
- **Test R² Score:** 96.98% ⭐
- **Overfitting Gap:** 1.92% (Excellent generalization)
- **Training Data:** 8,128 cars from CarDekho
- **Trees:** 200
- **Max Depth:** 20

**Feature Importance (Top 5):**
1. **max_power_bhp** - 70.54% 🔴 (Most Important!)
2. **car_age** - 9.75%
3. **year** - 9.12%
4. **torque_num** - 4.03%
5. **km_driven** - 1.80%

**Key Insight:** Maximum power alone explains 70% of price variance!

## 🛠️ Tech Stack

**Core:**
- Python 3.8+
- Pandas & NumPy - Data processing
- Scikit-learn - Machine learning
- Streamlit - Web application
- Plotly - Interactive visualizations
- Pickle - Model serialization

**Features:**
- Feature Engineering (8 new features)
- Label Encoding (categorical variables)
- Random Forest Regression (200 trees)
- Real-time predictions (<100ms)

## 🚀 Run Locally

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 500MB free disk space

### Installation

```bash
# Clone the repository
git clone https://github.com/sarvesh-devops-a/AutoValue-AI.git
cd AutoValue-AI

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Add Dataset

**Important:** The dataset is not included in the repository due to size.

**Option 1:** If you have the CarDekho dataset:
```bash
# Place the CSV file in the data directory
# File should be named: data/cars.csv
```

**Option 2:** Use your own dataset:
- Must have the same 13 columns (see data/README.md)
- Place as `data/cars.csv`

### Training the Model

```bash
# Train the model (required first time)
python src/train.py
```

**Expected Output:**
```
Loading data...
Dataset loaded: 8128 rows, 13 columns
Creating engineered features...
Training model...
Train R² Score: 0.9890
Test R² Score: 0.9698
Model saved successfully!
```

This will generate 3 model files in `models/` directory:
- car_price_model.pkl (~37 MB)
- label_encoders.pkl (~1 KB)
- feature_columns.pkl (~1 KB)

### Running the Application

```bash
# Start the Streamlit app
streamlit run app.py
```

**Access at:** http://localhost:8501

### Testing

```bash
# Test feature engineering
python test_features.py

# Test complete pipeline
python test_complete_pipeline.py

# Batch predictions
python batch_predict.py
```

## 📁 Project Structure

```
AutoValue-AI/
├── data/
│   └── cars.csv                      # Dataset (8,128 cars)
├── models/
│   ├── car_price_model.pkl          # Trained model (96.98%)
│   ├── label_encoders.pkl           # Category encoders
│   └── feature_columns.pkl          # Feature ordering
├── src/
│   └── train.py                     # Training pipeline
├── screenshots/                      # App screenshots
│   ├── overview.png
│   ├── predictor.png
│   └── deal_advisor.png
├── app.py                            # Streamlit web app
├── batch_predict.py                  # Batch predictions
├── test_features.py                  # Feature tests
├── test_complete_pipeline.py         # Pipeline tests
├── requirements.txt                  # Dependencies
├── README.md                         # This file
├── QUICK_START.md                    # Quick reference
├── FEATURES.md                       # Feature engineering guide
├── VALIDATION_REPORT.md              # QA report
├── DEMO.md                          # Usage guide
├── TROUBLESHOOTING.md               # Error solutions
└── PROJECT_SUMMARY.md               # Executive summary
```

## 📖 Documentation

- **[README.md](README.md)** - Complete project guide (this file)
- **[QUICK_START.md](QUICK_START.md)** - Quick reference and daily commands
- **[FEATURES.md](FEATURES.md)** - Feature engineering technical details
- **[DEMO.md](DEMO.md)** - Step-by-step usage demonstrations
- **[VALIDATION_REPORT.md](VALIDATION_REPORT.md)** - Quality assurance report
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues and solutions
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Executive summary

## 🎯 Usage Examples

### Example 1: Predict a Maruti Swift Price

**Input:**
- Brand: Maruti
- Year: 2015
- Kilometers: 50,000
- Fuel: Diesel
- Power: 74 BHP
- Torque: 190 Nm

**Output:** ₹ 555,823

### Example 2: Check if a Deal is Good

**Scenario:**
- Predicted Value: ₹ 609,964
- Asking Price: ₹ 550,000
- **Analysis:** Good deal! 9.8% below estimate ✅

## 🔧 Development

### Retrain Model with New Data

```bash
# Update data/cars.csv with new data
# Then retrain
python src/train.py

# Restart app
streamlit run app.py
```

### Run Tests

```bash
# All tests
python test_complete_pipeline.py

# Expected: All 7 tests PASS
```

## 🎓 Key Learnings

### Feature Engineering Impact
- Original features: 13
- Engineered features: +8 new
- Total features: 15
- **Accuracy improvement:** ~10 percentage points!

### Most Important Discoveries
1. **Power is King:** 70% of price explained by BHP
2. **Age Matters:** Depreciation captured by car_age
3. **Brand Premium:** Some brands command higher prices
4. **Usage Intensity:** km/year shows heavy usage

## 📊 Dataset Information

**Source:** CarDekho (Indian used car marketplace)

**Size:**
- 8,128 car records
- 13 original features
- 15 final features (after engineering)

**Features:**
- name, year, selling_price, km_driven
- fuel, seller_type, transmission, owner
- mileage, engine, max_power, torque, seats

**Engineered Features:**
- brand, car_age, km_per_year
- mileage_num, engine_cc, max_power_bhp
- torque_num, mileage_category

## ⚠️ Disclaimer

Predictions are estimates based on historical dataset patterns. They are **not** guaranteed market prices or professional vehicle inspections.

**Always:**
- Inspect the car physically
- Check accident history
- Verify service records
- Review all documents
- Take a test drive
- Get professional inspection

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

**Areas for improvement:**
- Add more features (location, condition, photos)
- Implement other ML models (XGBoost, LightGBM)
- Create REST API
- Deploy to cloud
- Add user authentication

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

**Sarvesh Patange**

- GitHub: [@sarvesh-devops-a](https://github.com/sarvesh-devops-a)
- Project: [AutoValue-AI](https://github.com/sarvesh-devops-a/AutoValue-AI)

## 🙏 Acknowledgments

- Dataset: CarDekho Vehicle Dataset
- ML Framework: Scikit-learn
- Web Framework: Streamlit
- Visualization: Plotly

---

## 📈 Project Stats

| Metric | Value |
|--------|-------|
| Accuracy | 96.98% R² |
| Training Samples | 8,128 |
| Features | 15 |
| Model Size | 1.2 MB |
| Prediction Speed | <100ms |
| Test Coverage | 7/7 (100%) |
| Documentation | 9 files |

---

**🌟 Star this repo if you find it helpful!**

**🔗 Access the app:** http://localhost:8501

---

*Last Updated: December 1, 2026*  
*Version: 1.0*  
*Status: Production-Ready ✅*
