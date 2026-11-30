# Car Price Prediction App

This is a Machine Learning web application that predicts the selling price of a used car.

I built this project to learn how to create an end-to-end ML project using Flask.

### What this project does
- Takes details of a car (like present price, km driven, fuel type, etc.)
- Predicts the resale price using a Random Forest model

### Tech Stack
- Python
- Flask
- Scikit-learn
- Pandas
- HTML & CSS

### Features Used
- Present Price
- Kilometers Driven
- Fuel Type
- Seller Type
- Transmission
- Number of Owners
- Car Age

### How I built it
1. Collected and cleaned the data
2. Trained a Random Forest Regressor model
3. Created a Flask web app
4. Deployed it on Render

### Challenges I Faced
- Understanding how to convert categorical data (Fuel Type, Transmission) into numbers
- Choosing the right model (I tried Linear Regression first, then used Random Forest)
- Deploying the project on Render for the first time

### Live Demo
[Click here to try the app](https://car-price-prediction-app-00au.onrender.com)

### How to run locally
```bash
pip install -r requirements.txt
python app.py
