import sys
import pandas as pd
import numpy as np
import os


def topsis(input_file, weights, impacts, output_file):

    # ------------------ File Check ------------------
    if not os.path.exists(input_file):
        print("Error: Input file not found.")
        sys.exit()

    try:
        data = pd.read_csv(input_file)
    except:
        print("Error: Unable to read the input file.")
        sys.exit()

    # ------------------ Column Check ------------------
    if data.shape[1] < 3:
        print("Error: Input file must contain three or more columns.")
        sys.exit()

    # ------------------ Numeric Check ------------------
    try:
        numeric_data = data.iloc[:, 1:].astype(float)
    except:
        print("Error: From 2nd to last columns must contain numeric values only.")
        sys.exit()

    # ------------------ Weights & Impacts Split ------------------
    weights = weights.split(',')
    impacts = impacts.split(',')

    # ------------------ Length Check ------------------
    if len(weights) != numeric_data.shape[1] or len(impacts) != numeric_data.shape[1]:
        print("Error: Number of weights, impacts and numeric columns must be the same.")
        sys.exit()

    # ------------------ Impact Validation ------------------
    for impact in impacts:
        if impact not in ['+', '-']:
            print("Error: Impacts must be either '+' or '-'.")
            sys.exit()

    # ------------------ Convert Weights ------------------
    try:
        weights = [float(w) for w in weights]
    except:
        print("Error: Weights must be numeric and separated by comma.")
        sys.exit()

    # ------------------ TOPSIS Calculation ------------------

    # Step 1: Normalize
    norm = np.sqrt((numeric_data ** 2).sum())
    normalized = numeric_data / norm

    # Step 2: Multiply weights
    weighted = normalized * weights

    # Step 3: Ideal Best & Worst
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

    # Step 4: Separation Measures
    s_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    s_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    # Step 5: Performance Score
    score = s_worst / (s_best + s_worst)

    data['Topsis Score'] = score
    data['Rank'] = data['Topsis Score'].rank(method='max', ascending=False)

    # ------------------ Output ------------------
    try:
        data.to_csv(output_file, index=False)
        print("TOPSIS successfully applied. Results saved to", output_file)
    except:
        print("Error: Could not write output file.")


# ------------------ Main ------------------
def main():
    import sys
    
    if len(sys.argv) != 5:
        print("Usage:")
        print("topsis <InputDataFile> <Weights> <Impacts> <OutputFile>")
        sys.exit()

    _, input_file, weights, impacts, output_file = sys.argv
    topsis(input_file, weights, impacts, output_file)


if __name__ == "__main__":
    main()

