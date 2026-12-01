# 🚀 AutoValue-AI - Quick Start Guide

## One-Time Setup (Already Done ✅)

```bash
# 1. Create virtual environment
python -m venv .venv

# 2. Activate environment
.venv\Scripts\activate

# 3. Install dependencies
pip install pandas numpy scikit-learn streamlit plotly joblib

# 4. Train the model
python src/train.py
```

---

## Daily Usage

### Start the Application
```bash
# 1. Activate environment (if not already active)
.venv\Scripts\activate

# 2. Run the web app
streamlit run app.py

# 3. Open browser to: http://localhost:8501
```

### Retrain the Model (if dataset changes)
```bash
python src/train.py
```

### Test Feature Engineering
```bash
python test_features.py
```

---

## Quick Commands

| Command | Purpose |
|---------|---------|
| `.venv\Scripts\activate` | Activate virtual environment |
| `python src/train.py` | Train/retrain the model |
| `streamlit run app.py` | Start web application |
| `python test_features.py` | Test feature engineering |
| `deactivate` | Exit virtual environment |

---

## Project Files

### Core Files
- **app.py** - Streamlit web application (run this!)
- **src/train.py** - Model training script
- **data/cars.csv** - Dataset (8,128 cars)
- **test_features.py** - Feature engineering tests

### Generated Files (Don't Edit)
- **models/car_price_model.pkl** - Trained model
- **models/label_encoders.pkl** - Category encoders
- **models/feature_columns.pkl** - Feature ordering

---

## Application URLs

### Local (Your Computer)
http://localhost:8501

### Network (Same WiFi)
http://10.183.209.192:8501

### External (Public IP)
http://152.59.24.154:8501

---

## Common Issues & Solutions

### Issue: "Model not found"
**Solution:** Run `python src/train.py` first

### Issue: "Module not found"
**Solution:** Activate virtual environment: `.venv\Scripts\activate`

### Issue: "Port already in use"
**Solution:** Stop other Streamlit apps or use: `streamlit run app.py --server.port 8502`

### Issue: "Dataset not found"
**Solution:** Verify `data/cars.csv` exists

---

## Model Information

**Algorithm:** Random Forest Regressor  
**Accuracy:** 96.98% R² Score  
**Features:** 15 (8 engineered + 7 original)  
**Training Size:** 8,128 cars  
**Most Important Feature:** max_power_bhp (70.5%)

---

## Input Format Examples

When using the app, enter technical specs in these formats:

| Field | Example Format |
|-------|----------------|
| Mileage | `23.4 kmpl` or `17.3 km/kg` |
| Engine | `1500 CC` or `1248 CC` |
| Power | `80 bhp` or `74.5 bhp` |
| Torque | `150Nm@ 2000rpm` or `190Nm@ 2500rpm` |

---

## Feature Engineering Pipeline

```
Input: Raw car data (13 columns)
   ↓
Extract brand from name
   ↓
Calculate car age
   ↓
Calculate km/year
   ↓
Extract numeric values from text
   ↓
Categorize mileage
   ↓
Output: 15 features ready for prediction
```

---

## Need Help?

1. Check **SUCCESS.md** for detailed explanation
2. Check **README.md** for full documentation
3. Run `python test_features.py` to verify setup
4. Check model performance: `python src/train.py`

---

**Status:** ✅ Operational  
**Version:** 1.0  
**Last Updated:** December 2026
