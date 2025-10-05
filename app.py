from flask import Flask, request, jsonify
import joblib
import pandas as pd
import numpy as np

# Create the Flask app
app = Flask(__name__)

# --- Load the saved model and scaler ---
model = joblib.load('fraud_model.joblib')
scaler = joblib.load('scaler.joblib')

# --- Define the prediction endpoint ---
@app.route('/predict', methods=['POST'])
def predict():
    # Get the JSON data from the request
    data = request.get_json()
    
    # Convert the data into a pandas DataFrame
    # Note: We expect the input data to be a dictionary like {'V1':-1.35, 'V2':-0.07, ... , 'Amount':149.62}
    input_df = pd.DataFrame([data])
    
    # --- 1. Preprocess the Input Data ---
    # Apply the loaded scaler to the 'Amount'
    input_df['scaled_Amount'] = scaler.transform(input_df['Amount'].values.reshape(-1, 1))
    
    # Drop the original 'Amount' and ensure column order is the same as training
    input_df = input_df.drop('Amount', axis=1)
    
    # --- 2. Make a Prediction ---
    prediction = model.predict(input_df)
    
    # Convert prediction to a standard integer
    result = int(prediction[0])

    # Return the result as JSON
    return jsonify({'is_fraud': result})

# --- Run the App ---
if __name__ == '__main__':
    app.run(debug=True)