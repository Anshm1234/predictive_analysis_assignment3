from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import os
import re
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


# ---------------- EMAIL VALIDATION ----------------
def valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)


# ---------------- TOPSIS FUNCTION ----------------
def topsis(input_file, weights, impacts, output_file):

    data = pd.read_csv(input_file)

    if data.shape[1] < 3:
        return "Input file must contain at least 3 columns"

    try:
        numeric_data = data.iloc[:, 1:].astype(float)
    except:
        return "From 2nd to last columns must contain numeric values only"

    weights = weights.split(',')
    impacts = impacts.split(',')

    if len(weights) != len(impacts):
        return "Number of weights must equal number of impacts"

    if len(weights) != numeric_data.shape[1]:
        return "Weights/Impacts must match number of numeric columns"

    for impact in impacts:
        if impact not in ['+', '-']:
            return "Impacts must be either '+' or '-'"

    try:
        weights = [float(w) for w in weights]
    except:
        return "Weights must be numeric and separated by comma"

    # Normalize
    norm = np.sqrt((numeric_data ** 2).sum())
    normalized = numeric_data / norm

    # Weighted
    weighted = normalized * weights

    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    s_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    s_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    score = s_worst / (s_best + s_worst)

    data['Topsis Score'] = score
    data['Rank'] = data['Topsis Score'].rank(method='max', ascending=False)

    data.to_csv(output_file, index=False)

    return "Success"


# ---------------- EMAIL SENDER ----------------
def send_email(receiver_email, attachment_path):

    sender_email = "amadaan_be23@thapar.edu"
    sender_password = "Anshm@15072005"

    msg = EmailMessage()
    msg['Subject'] = "TOPSIS Result File"
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg.set_content("Please find attached TOPSIS result file.")

    with open(attachment_path, 'rb') as f:
        msg.add_attachment(f.read(),
                           maintype='application',
                           subtype='octet-stream',
                           filename='result.csv')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)


# ---------------- ROUTE ----------------
@app.route('/topsis', methods=['POST'])
def run_topsis():

    file = request.files.get('file')
    weights = request.form.get('weights')
    impacts = request.form.get('impacts')
    email = request.form.get('email')

    if not file or not weights or not impacts or not email:
        return jsonify({"error": "All fields are required"}), 400

    if not valid_email(email):
        return jsonify({"error": "Invalid email format"}), 400

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(input_path)

    output_path = os.path.join(RESULT_FOLDER, "result.csv")

    result = topsis(input_path, weights, impacts, output_path)

    if result != "Success":
        return jsonify({"error": result}), 400

    send_email(email, output_path)

    return jsonify({"message": "Result sent to email successfully!"})


if __name__ == "__main__":
    app.run(debug=True)
