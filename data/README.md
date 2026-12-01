# Data Directory

## Dataset Required

This directory should contain the CarDekho vehicle dataset:

**File:** `cars.csv`

### Download Instructions

The dataset file is not included in the repository due to size constraints (1MB+).

**Option 1: Use Provided Dataset**
If you received this project with the dataset, place `cars.csv` in this directory.

**Option 2: Download from Source**
Download the CarDekho Vehicle Dataset and place it here as `cars.csv`.

### Expected Format

The CSV file should have these columns:
- name
- year
- selling_price
- km_driven
- fuel
- seller_type
- transmission
- owner
- mileage
- engine
- max_power
- torque
- seats

### Dataset Stats

- **Rows:** 8,128 cars
- **Columns:** 13 features
- **Size:** ~1 MB
- **Source:** CarDekho (Indian used car marketplace)

### After Adding Dataset

Once you place `cars.csv` in this directory:

```bash
# Train the model
python src/train.py

# This will generate model files in models/ directory
```

### Verification

Check if dataset is correctly placed:

```bash
# Windows
dir data\cars.csv

# macOS/Linux  
ls data/cars.csv
```

You should see a file approximately 1MB in size.
