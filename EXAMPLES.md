# TOPSIS Examples and Test Cases

## Example 1: Model Selection (Default Example)

### Input Data (data.csv):
```csv
Model,Corr,Rseq,RMSE,Accuracy
M1,0.79,0.62,1.25,60.89
M2,0.66,0.44,2.89,63.07
M3,0.56,0.31,1.57,62.87
M4,0.82,0.67,2.68,70.19
M5,0.75,0.56,1.73,63.65
M6,0.71,0.50,2.41,66.28
M7,0.88,0.77,1.12,73.45
M8,0.63,0.40,2.95,58.92
```

### Command:
```bash
python3 topsis.py data.csv "1,1,1,2" "+,+,-,+" output-result.csv
```

### Parameters Explanation:
- **Weights**: "1,1,1,2" - Accuracy is twice as important as other criteria
- **Impacts**: "+,+,-,+" 
  - Corr: + (higher correlation is better)
  - Rseq: + (higher R-squared is better)
  - RMSE: - (lower error is better)
  - Accuracy: + (higher accuracy is better)

### Expected Output:
The model M7 should rank first with the highest TOPSIS score, as it has the best overall performance.

---

## Example 2: Different Weight Configuration

### Command:
```bash
python3 topsis.py data.csv "2,3,1,4" "+,+,-,+" output-custom.csv
```

This gives more importance to R-squared (3) and Accuracy (4).

---

## Test Cases

### Test Case 1: Missing Parameters ❌
```bash
python3 topsis.py data.csv
```
**Expected Error**: "Incorrect number of parameters."

---

### Test Case 2: File Not Found ❌
```bash
python3 topsis.py nonexistent.csv "1,1,1,2" "+,+,-,+" output.csv
```
**Expected Error**: "File 'nonexistent.csv' not found."

---

### Test Case 3: Less Than 3 Columns ❌
```bash
python3 topsis.py test_small.csv "1" "+" output.csv
```
**Expected Error**: "Input file must contain three or more columns."

---

### Test Case 4: Non-Numeric Values ❌
```bash
python3 topsis.py test_nonnumeric.csv "1,1,1,2" "+,+,-,+" output.csv
```
**Expected Error**: "Column contains non-numeric values."

---

### Test Case 5: Mismatched Dimensions ❌
```bash
python3 topsis.py data.csv "1,1" "+,+,-,+" output.csv
```
**Expected Error**: "Number of weights (2) must equal number of numeric columns (4)."

---

### Test Case 6: Invalid Impacts ❌
```bash
python3 topsis.py data.csv "1,1,1,2" "+,*,-,+" output.csv
```
**Expected Error**: "Impacts must be either '+' or '-'."

---

## Running All Tests

To run all tests at once:
```bash
bash test_all.sh
```

---

## Understanding the Results

### Output Columns:
1. **Original columns**: All data from input file
2. **Topsis Score**: Performance score (0 to 1)
   - 1.0 = Best alternative
   - 0.0 = Worst alternative
3. **Rank**: Final ranking (1 = Best, higher number = worse)

### Interpretation:
- The alternative with TOPSIS score closest to 1 is the best choice
- Rank 1 indicates the top-performing alternative
- Consider the score differences to understand how much better one alternative is compared to others

---

## Common Use Cases

### 1. Model Selection in Machine Learning
Criteria: Accuracy, Precision, Recall, F1-Score, Training Time
```bash
python3 topsis.py models.csv "3,2,2,3,1" "+,+,+,+,-" results.csv
```

### 2. Product Selection
Criteria: Price, Quality, Warranty, Features
```bash
python3 topsis.py products.csv "2,3,1,2" "-,+,+,+" results.csv
```

### 3. Employee Performance Evaluation
Criteria: Productivity, Quality, Teamwork, Innovation
```bash
python3 topsis.py employees.csv "3,3,2,2" "+,+,+,+" results.csv
```

### 4. Investment Decision
Criteria: Return, Risk, Liquidity, Growth
```bash
python3 topsis.py investments.csv "4,2,2,3" "+,-,+,+" results.csv
```
