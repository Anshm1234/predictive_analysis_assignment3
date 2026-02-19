# TOPSIS Web Service

This web service allows users to upload a CSV file and compute TOPSIS ranking.

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Run the server:

python app.py

3. Open Postman

POST request to:

http://127.0.0.1:5000/topsis

Form-data fields:

file     → Upload CSV file  
weights  → Comma separated weights (e.g., 1,1,1,2)  
impacts  → Comma separated impacts (+ or -)  
email    → Valid email format  

## Validations Implemented

- Number of weights = number of impacts
- Impacts must be + or -
- Weights must be numeric
- Email format validation
- Minimum 3 columns required
- Numeric values from 2nd column onward

## Output

The result file is generated and downloaded automatically.
