# Topsis-Ansh-12345678

A Python package implementing the TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) method.

## Installation

pip install Topsis-Ansh-12345678

## Usage

topsis <InputDataFile> <Weights> <Impacts> <OutputFile>

Example:

topsis data.csv 1,1,1,2 +,+,-,+ result.csv

## Input Requirements

- Minimum 3 columns
- First column: Alternatives (non-numeric allowed)
- Remaining columns: Numeric values only
- Weights separated by commas
- Impacts must be + or -

## Output

Adds:
- Topsis Score
- Rank

Higher score = better alternative
