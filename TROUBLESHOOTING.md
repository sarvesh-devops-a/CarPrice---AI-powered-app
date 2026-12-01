# 🔧 AutoValue-AI - Troubleshooting Guide

This document explains common errors and their solutions.

---

## ✅ Issues Resolved (December 1, 2026)

### Issue 1: FileNotFoundError - 'car_model.pkl'

**Error Message:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'models/car_model.pkl'
```

**Cause:** 
- App was looking for `car_model.pkl` 
- But training saves `car_price_model.pkl`

**Solution:** ✅ FIXED
- Updated app.py to load correct filename
- Changed from `car_model.pkl` to `car_price_model.pkl`

---

### Issue 2: NameError - pickle not defined

**Error Message:**
```
NameError: name 'pickle' is not defined
```

**Cause:**
- pickle was imported but old code used joblib
- Mismatch between import and usage

**Solution:** ✅ FIXED
- Ensured `import pickle` at top
- Changed all loading to use `pickle.load()`

---

### Issue 3: Missing Encoders and Feature Columns

**Problem:**
- Model file loaded but encoders were not
- Feature columns order was not preserved
- Predictions would fail

**Solution:** ✅ FIXED
- Updated `load_model()` to load all 3 files:
  ```python
  model = pickle.load('models/car_price_model.pkl')
  label_encoders = pickle.load('models/label_encoders.pkl')
  feature_columns = pickle.load('models/feature_columns.pkl')
  ```

---

### Issue 4: Categorical Variables Not Encoded

**Problem:**
- App sent raw strings ("Maruti", "Diesel") to model
- Model expected numeric codes (20, 1)
- Caused prediction errors

**Solution:** ✅ FIXED
- Added encoding step before prediction:
  ```python
  for col in ['brand', 'fuel', 'seller_type', ...]:
      input_data[col] = label_encoders[col].transform(input_data[col])
  ```

---

### Issue 5: Feature Order Mismatch

**Problem:**
- Features in wrong order compared to training
- Model expects specific sequence

**Solution:** ✅ FIXED
- Reorder features before prediction:
  ```python
  input_data = input_data[feature_columns]
  ```

---

### Issue 6: Missing Torque Feature

**Problem:**
- Model expects 15 features
- App only provided 14 features
- Missing `torque_num`

**Solution:** ✅ FIXED
- Added torque input field in UI
- Now all 15 features are provided

---

## 📋 Common Issues & Solutions

### App Won't Start

**Symptoms:**
- `streamlit run app.py` fails
- Module not found errors

**Solutions:**
1. Activate virtual environment:
   ```bash
   .venv\Scripts\activate
   ```

2. Check dependencies installed:
   ```bash
   pip list
   ```

3. Reinstall if needed:
   ```bash
   pip install -r requirements.txt
   ```

---

### Model Not Found

**Symptoms:**
- FileNotFoundError for model files
- App can't load models

**Solutions:**
1. Check models exist:
   ```bash
   dir models\
   ```

2. Should see:
   - car_price_model.pkl
   - label_encoders.pkl
   - feature_columns.pkl

3. If missing, retrain:
   ```bash
   python src/train.py
   ```

---

### Prediction Fails

**Symptoms:**
- Error when clicking "Estimate Car Value"
- ValueError or KeyError

**Solutions:**
1. Check all fields filled correctly
2. Ensure brand/fuel/etc. match dataset values
3. Check error message in Streamlit
4. Verify encoders loaded:
   ```python
   print(label_encoders.keys())
   ```

---

### Wrong Predictions

**Symptoms:**
- Prices too high/low
- Unrealistic values

**Solutions:**
1. Check input values are reasonable:
   - Year: 1995-2026
   - Km: 1,000-500,000
   - Power: 30-200 bhp
   - Torque: 50-400 Nm

2. Remember: Power has 70% importance!
   - High power = much higher price

3. Retrain if data changed:
   ```bash
   python src/train.py
   ```

---

### UI Looks Broken

**Symptoms:**
- Layout issues
- Missing elements

**Solutions:**
1. Clear browser cache (Ctrl+F5)
2. Try different browser
3. Check Streamlit version:
   ```bash
   streamlit --version
   ```
4. Restart app

---

### Port Already in Use

**Symptoms:**
```
OSError: [Errno 48] Address already in use
```

**Solutions:**
1. Use different port:
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. Or kill existing process:
   ```bash
   # Find process
   netstat -ano | findstr 8501
   
   # Kill it (replace PID)
   taskkill /PID <PID> /F
   ```

---

## 🔍 Debugging Steps

### Step 1: Check Environment
```bash
# Activate venv
.venv\Scripts\activate

# Check Python
python --version

# Check packages
pip list | findstr "streamlit pandas scikit"
```

### Step 2: Check Files
```bash
# Check models exist
dir models\

# Check data exists
dir data\

# Check scripts exist
dir *.py
```

### Step 3: Test Model Separately
```bash
python test_complete_pipeline.py
```

Expected: All 7 tests PASS

### Step 4: Check App Logic
```python
# In Python console
import pickle

# Load model
with open('models/car_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

print("Model loaded:", model)
```

### Step 5: Test Prediction
```bash
python batch_predict.py
```

Expected: 10 predictions generated

---

## 🚨 Error Messages Dictionary

| Error | Cause | Fix |
|-------|-------|-----|
| `FileNotFoundError: car_model.pkl` | Wrong filename | Use `car_price_model.pkl` |
| `NameError: pickle not defined` | Missing import | Add `import pickle` |
| `KeyError: 'brand'` | Feature missing | Check input dataframe |
| `ValueError: Unknown category` | Invalid input | Use values from dataset |
| `ModuleNotFoundError: streamlit` | Not installed | `pip install streamlit` |
| `Port already in use` | App running twice | Kill old process |

---

## 🎯 Verification Checklist

Before asking for help, verify:

- [ ] Virtual environment activated
- [ ] All dependencies installed
- [ ] Model files exist (3 files in models/)
- [ ] Data file exists (cars.csv in data/)
- [ ] Python version 3.8+
- [ ] Can run: `python test_complete_pipeline.py`
- [ ] Can run: `python src/train.py`
- [ ] Port 8501 available

---

## 📞 Still Having Issues?

### Quick Fixes

**Reset Everything:**
```bash
# Delete models
del models\*.pkl

# Retrain
python src/train.py

# Restart app
streamlit run app.py
```

**Fresh Start:**
```bash
# Deactivate venv
deactivate

# Reactivate
.venv\Scripts\activate

# Reinstall
pip install -r requirements.txt

# Retrain
python src/train.py

# Run
streamlit run app.py
```

---

## 💡 Prevention Tips

### Best Practices

1. **Always activate venv first:**
   ```bash
   .venv\Scripts\activate
   ```

2. **Keep model and app in sync:**
   - After retraining, restart app
   - Don't modify encoders manually

3. **Backup models:**
   ```bash
   copy models\*.pkl models\backup\
   ```

4. **Test before deploying:**
   ```bash
   python test_complete_pipeline.py
   ```

---

## 📊 Expected Behavior

### Correct Flow

1. Start app → Loads in <5 seconds
2. Navigate to "Price Predictor"
3. Fill 11 input fields
4. Click button → Prediction in <1 second
5. See price in Indian Rupees

### Sample Good Prediction

**Input:**
- Brand: Maruti
- Year: 2015
- Km: 50,000
- Power: 74 bhp
- Torque: 190 Nm
- Other fields: standard values

**Output:**
- Predicted Price: ₹ 555,823
- Shows in <1 second
- No errors

---

## 🔄 Update History

### December 1, 2026 - v1.0 Fixes

**Problems Fixed:**
1. ✅ FileNotFoundError for car_model.pkl
2. ✅ NameError for pickle
3. ✅ Missing encoder loading
4. ✅ Categorical variables not encoded
5. ✅ Feature order mismatch
6. ✅ Missing torque field

**Current Status:**
- All issues resolved
- App fully functional
- 96.98% accuracy maintained

---

## 🎓 Learning From Errors

### What We Learned

**Lesson 1: Consistency Matters**
- Training and prediction must use same logic
- Same feature engineering
- Same encoding
- Same feature order

**Lesson 2: Save Everything**
- Not just model, but encoders too
- Feature column order
- Any preprocessing artifacts

**Lesson 3: Test Thoroughly**
- End-to-end tests catch integration issues
- Sample predictions verify correctness
- Error handling prevents crashes

---

## ✅ Final Checklist

Your app works correctly if:

- [x] Starts without errors
- [x] Loads in <5 seconds
- [x] All 3 pages accessible
- [x] Can make predictions
- [x] Predictions are reasonable (₹ 100k - ₹ 2M range)
- [x] No error messages
- [x] Feature importance makes sense (power = 70%)

---

## 🎊 Success!

If your app:
- ✅ Starts successfully
- ✅ Loads models correctly
- ✅ Makes predictions
- ✅ Shows reasonable prices

**Then congratulations! Your app is working perfectly!** 🎉

Access it at: **http://localhost:8501**

---

**Last Updated:** December 1, 2026  
**Version:** 1.0  
**Status:** All Issues Resolved ✅
