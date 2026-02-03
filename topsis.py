#!/usr/bin/env python3
"""
TOPSIS Implementation
Technique for Order of Preference by Similarity to Ideal Solution

Usage:
    python topsis.py <InputDataFile> <Weights> <Impacts> <OutputResultFileName>

Example:
    python topsis.py data.csv "1,1,1,2" "+,+,-,+" output-result.csv
"""

import sys
import pandas as pd
import numpy as np
import os


def print_error(message):
    """Print error message and exit"""
    print(f"Error: {message}")
    sys.exit(1)


def validate_inputs(args):
    """Validate command line arguments"""
    if len(args) != 5:
        print_error("Incorrect number of parameters.\nUsage: python topsis.py <InputDataFile> <Weights> <Impacts> <OutputResultFileName>")
    
    input_file = args[1]
    weights_str = args[2]
    impacts_str = args[3]
    output_file = args[4]
    
    return input_file, weights_str, impacts_str, output_file


def validate_file(input_file):
    """Check if input file exists"""
    if not os.path.exists(input_file):
        print_error(f"File '{input_file}' not found.")


def load_data(input_file):
    """Load data from CSV file"""
    try:
        df = pd.read_csv(input_file)
        return df
    except Exception as e:
        print_error(f"Error reading file: {str(e)}")


def validate_dataframe(df):
    """Validate the dataframe structure"""
    # Check if dataframe has at least 3 columns
    if df.shape[1] < 3:
        print_error("Input file must contain three or more columns.")
    
    # Check if columns from 2nd to last contain numeric values only
    numeric_columns = df.iloc[:, 1:]
    for col in numeric_columns.columns:
        if not pd.api.types.is_numeric_dtype(numeric_columns[col]):
            # Try to convert to numeric
            try:
                numeric_columns[col] = pd.to_numeric(numeric_columns[col])
            except:
                print_error(f"Column '{col}' contains non-numeric values. All columns from 2nd to last must be numeric.")
    
    return numeric_columns


def parse_weights(weights_str):
    """Parse and validate weights"""
    try:
        weights = [float(w.strip()) for w in weights_str.split(',')]
        return np.array(weights)
    except:
        print_error("Weights must be numeric values separated by commas.")


def parse_impacts(impacts_str):
    """Parse and validate impacts"""
    impacts = [i.strip() for i in impacts_str.split(',')]
    
    for impact in impacts:
        if impact not in ['+', '-']:
            print_error("Impacts must be either '+' or '-'.")
    
    return impacts


def validate_dimensions(numeric_data, weights, impacts):
    """Validate that dimensions match"""
    n_cols = numeric_data.shape[1]
    
    if len(weights) != n_cols:
        print_error(f"Number of weights ({len(weights)}) must equal number of numeric columns ({n_cols}).")
    
    if len(impacts) != n_cols:
        print_error(f"Number of impacts ({len(impacts)}) must equal number of numeric columns ({n_cols}).")


def normalize_data(data):
    """Normalize the decision matrix using vector normalization"""
    normalized = data.copy()
    for col in range(data.shape[1]):
        column_sum_sq = np.sqrt(np.sum(data[:, col] ** 2))
        if column_sum_sq != 0:
            normalized[:, col] = data[:, col] / column_sum_sq
    return normalized


def apply_weights(normalized_data, weights):
    """Apply weights to normalized data"""
    return normalized_data * weights


def calculate_ideal_solutions(weighted_data, impacts):
    """Calculate ideal best and worst solutions"""
    ideal_best = np.zeros(weighted_data.shape[1])
    ideal_worst = np.zeros(weighted_data.shape[1])
    
    for i, impact in enumerate(impacts):
        if impact == '+':
            ideal_best[i] = np.max(weighted_data[:, i])
            ideal_worst[i] = np.min(weighted_data[:, i])
        else:  # impact == '-'
            ideal_best[i] = np.min(weighted_data[:, i])
            ideal_worst[i] = np.max(weighted_data[:, i])
    
    return ideal_best, ideal_worst


def calculate_distances(weighted_data, ideal_best, ideal_worst):
    """Calculate Euclidean distances from ideal best and worst"""
    distance_best = np.sqrt(np.sum((weighted_data - ideal_best) ** 2, axis=1))
    distance_worst = np.sqrt(np.sum((weighted_data - ideal_worst) ** 2, axis=1))
    
    return distance_best, distance_worst


def calculate_topsis_score(distance_best, distance_worst):
    """Calculate TOPSIS score (performance score)"""
    # Avoid division by zero
    denominator = distance_best + distance_worst
    score = np.where(denominator == 0, 0, distance_worst / denominator)
    return score


def calculate_rank(scores):
    """Calculate ranks based on TOPSIS scores (higher score = better rank)"""
    # Rank in descending order (highest score gets rank 1)
    return scores.argsort()[::-1].argsort() + 1


def topsis(input_file, weights_str, impacts_str, output_file):
    """Main TOPSIS implementation"""
    
    # Validate file exists
    validate_file(input_file)
    
    # Load data
    df = load_data(input_file)
    
    # Validate dataframe structure
    numeric_data = validate_dataframe(df)
    
    # Parse weights and impacts
    weights = parse_weights(weights_str)
    impacts = parse_impacts(impacts_str)
    
    # Validate dimensions
    validate_dimensions(numeric_data, weights, impacts)
    
    # Convert to numpy array for calculations
    data_array = numeric_data.values.astype(float)
    
    # Step 1: Normalize the decision matrix
    normalized_data = normalize_data(data_array)
    
    # Step 2: Apply weights
    weighted_data = apply_weights(normalized_data, weights)
    
    # Step 3: Calculate ideal best and worst solutions
    ideal_best, ideal_worst = calculate_ideal_solutions(weighted_data, impacts)
    
    # Step 4: Calculate distances from ideal solutions
    distance_best, distance_worst = calculate_distances(weighted_data, ideal_best, ideal_worst)
    
    # Step 5: Calculate TOPSIS score
    topsis_score = calculate_topsis_score(distance_best, distance_worst)
    
    # Step 6: Calculate rank
    rank = calculate_rank(topsis_score)
    
    # Create output dataframe
    output_df = df.copy()
    output_df['Topsis Score'] = topsis_score
    output_df['Rank'] = rank
    
    # Save to output file
    try:
        output_df.to_csv(output_file, index=False)
        print(f"TOPSIS analysis completed successfully!")
        print(f"Results saved to '{output_file}'")
    except Exception as e:
        print_error(f"Error writing output file: {str(e)}")


def main():
    """Main entry point"""
    # Validate command line arguments
    input_file, weights_str, impacts_str, output_file = validate_inputs(sys.argv)
    
    # Run TOPSIS
    topsis(input_file, weights_str, impacts_str, output_file)


if __name__ == "__main__":
    main()
