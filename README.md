# TOPSIS Implementation in Python

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📖 Overview
This is a Python implementation of **TOPSIS** (Technique for Order of Preference by Similarity to Ideal Solution), a multi-criteria decision analysis method used for ranking alternatives based on multiple criteria.

## 🎯 What is TOPSIS?
TOPSIS is a method of compensatory aggregation that compares a set of alternatives by identifying weights for each criterion, normalizing scores for each criterion and calculating the geometric distance between each alternative and the ideal alternative, which is the best score in each criterion.

### 🌟 Features
- ✅ Complete TOPSIS implementation with all validation checks
- ✅ Command-line interface for easy usage
- ✅ Comprehensive error handling
- ✅ Support for both benefit (+) and cost (-) criteria
- ✅ CSV input/output format
- ✅ Well-documented and maintainable code
- ✅ Test suite included

### TOPSIS Algorithm Steps:
1. **Normalize the decision matrix**: Convert the decision matrix to a normalized form
2. **Apply weights**: Multiply each column of the normalized matrix by its associated weight
3. **Identify ideal solutions**: Determine the ideal best and ideal worst values for each criterion
4. **Calculate separation measures**: Calculate the Euclidean distance of each alternative from the ideal best and ideal worst
5. **Calculate relative closeness**: Calculate the performance score for each alternative
6. **Rank alternatives**: Rank the alternatives based on their performance scores

## 📦 Installation

### Prerequisites
- Python 3.6 or higher
- pip package manager

### Install Dependencies
```bash
pip install -r requirements.txt
```

Or install packages manually:
```bash
pip install pandas numpy
```

## Usage

### Command Line Syntax
```bash
python topsis.py <InputDataFile> <Weights> <Impacts> <OutputResultFileName>
```

### Parameters:
- **InputDataFile**: Path to the CSV file containing the decision matrix
- **Weights**: Comma-separated weights for each criterion (e.g., "1,1,1,2")
- **Impacts**: Comma-separated impacts for each criterion, either '+' (benefit) or '-' (cost) (e.g., "+,+,-,+")
- **OutputResultFileName**: Path for the output CSV file with results

### Example
```bash
python topsis.py data.csv "1,1,1,2" "+,+,-,+" output-result.csv
```

## Input File Format
The input CSV file should have:
- First column: Name/ID of alternatives
- Remaining columns: Numeric criteria values

Example (`data.csv`):
```csv
Model,Corr,Rseq,RMSE,Accuracy
M1,0.79,0.62,1.25,60.89
M2,0.66,0.44,2.89,63.07
M3,0.56,0.31,1.57,62.87
M4,0.82,0.67,2.68,70.19
M5,0.75,0.56,1.73,63.65
```

### Impacts Explanation:
- **'+'**: Beneficial criterion (higher is better) - e.g., Accuracy, Profit
- **'-'**: Cost criterion (lower is better) - e.g., Error, Cost, Time

## Output Format
The output file will contain:
- All original columns
- **Topsis Score**: Performance score (0 to 1, higher is better)
- **Rank**: Ranking of alternatives (1 is best)

## Error Handling
The program validates:
- ✅ Correct number of parameters
- ✅ File existence
- ✅ Minimum 3 columns in input file
- ✅ Numeric values in criteria columns (2nd to last)
- ✅ Matching dimensions (weights, impacts, and columns)
- ✅ Valid impact values ('+' or '-')
- ✅ Comma-separated weights and impacts

## Examples

### Example 1: Model Selection
```bash
python topsis.py data.csv "1,1,1,2" "+,+,-,+" output-result.csv
```
This evaluates models where:
- Corr (Correlation): weight=1, higher is better (+)
- Rseq (R-squared): weight=1, higher is better (+)
- RMSE (Root Mean Square Error): weight=1, lower is better (-)
- Accuracy: weight=2, higher is better (+)

### Example 2: Custom Weights
```bash
python topsis.py data.csv "2,3,1,4" "+,+,-,+" results.csv
```

## Test Cases

### Test with invalid parameters:
```bash
# Missing parameters
python topsis.py data.csv

# File not found
python topsis.py nonexistent.csv "1,1,1" "+,+,-" output.csv

# Mismatched dimensions
python topsis.py data.csv "1,1" "+,+,-,+" output.csv

# Invalid impacts
python topsis.py data.csv "1,1,1,1" "+,*,-,+" output.csv
```

## References
- [TOPSIS on Wikipedia](https://en.wikipedia.org/wiki/TOPSIS)
- [TOPSIS Tutorial](https://www.youtube.com/watch?v=7OoKJHw9RrM)

## 📂 Project Structure
```
TOPSIS-Implementation/
├── topsis.py              # Main TOPSIS implementation
├── data.csv               # Sample input dataset
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── EXAMPLES.md            # Usage examples
├── LICENSE                # MIT License
├── test_all.sh           # Automated test suite
├── demo.py                # Interactive demonstration
└── test files/            # Test data files
```

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/yourusername/topsis-implementation/issues).

## 👤 Author
**Suyash Srivastava**

## 📝 License
This project is [MIT](LICENSE) licensed.

## ⭐ Show your support
Give a ⭐️ if this project helped you!

## 📧 Contact
For any questions or suggestions, please feel free to reach out!
