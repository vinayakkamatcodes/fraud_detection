import requests
import json

# The URL where your Flask app is running
url = 'http://127.0.0.1:5000/predict'

# A sample transaction data point (replace with a real one from your data for better testing)
# It must contain all 30 features your model was trained on.
test_transaction = {
    'Time': 8652,
    'V1': -4.79, 'V2': -4.91, 'V3': -0.84, 'V4': -1.33, 'V5': -4.01,
    'V6': -1.36, 'V7': 2.76, 'V8': -0.96, 'V9': -1.25, 'V10': -3.53,
    'V11': -0.73, 'V12': 0.86, 'V13': 0.77, 'V14': -0.04, 'V15': -1.20,
    'V16': -0.22, 'V17': -0.30, 'V18': 0.22, 'V19': -0.81, 'V20': -1.09,
    'V21': -0.24, 'V22': 0.28, 'V23': 1.08, 'V24': 0.63, 'V25': 0.22,
    'V26': -0.21, 'V27': -0.53, 'V28': -0.42,
    'Amount': 88.40
}

# Send the POST request with the JSON data
response = requests.post(url, json=test_transaction)

# Print the prediction from the API
print("API Response:")
print(response.json())