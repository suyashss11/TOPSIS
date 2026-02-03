#!/bin/bash
# Test script for TOPSIS implementation

echo "========================================="
echo "TOPSIS Implementation - Test Suite"
echo "========================================="
echo ""

# Test 1: Valid execution
echo "Test 1: Valid execution with sample data"
python3 topsis.py data.csv "1,1,1,2" "+,+,-,+" output-result.csv
echo ""

# Test 2: Incorrect number of parameters
echo "Test 2: Incorrect number of parameters"
python3 topsis.py data.csv
echo ""

# Test 3: File not found
echo "Test 3: File not found"
python3 topsis.py nonexistent.csv "1,1,1,2" "+,+,-,+" output.csv
echo ""

# Test 4: Less than 3 columns
echo "Test 4: Less than 3 columns"
python3 topsis.py test_small.csv "1" "+" output.csv
echo ""

# Test 5: Non-numeric values
echo "Test 5: Non-numeric values in data"
python3 topsis.py test_nonnumeric.csv "1,1,1,2" "+,+,-,+" output.csv
echo ""

# Test 6: Mismatched weights dimension
echo "Test 6: Mismatched weights dimension"
python3 topsis.py data.csv "1,1" "+,+,-,+" output.csv
echo ""

# Test 7: Mismatched impacts dimension
echo "Test 7: Mismatched impacts dimension"
python3 topsis.py data.csv "1,1,1,2" "+,+" output.csv
echo ""

# Test 8: Invalid impact values
echo "Test 8: Invalid impact values"
python3 topsis.py data.csv "1,1,1,2" "+,*,-,+" output.csv
echo ""

# Test 9: Different weight configuration
echo "Test 9: Different weight configuration"
python3 topsis.py data.csv "2,3,1,4" "+,+,-,+" output-test9.csv
echo ""

echo "========================================="
echo "All tests completed!"
echo "========================================="
