# FDE Technical Screen - Package Sorting System

## Overview

This solution implements an automated package classification system for a robotics warehouse. The system sorts packages into three categories (STANDARD, SPECIAL, REJECTED) based on size and mass criteria.

## How the Logic Works

### Classification Criteria

1. **Bulky Package Detection**
   - A package is considered **bulky** if ANY of the following conditions are met:
     - Volume (width × height × length) ≥ 1,000,000 cm³
     - Width ≥ 150 cm
     - Height ≥ 150 cm
     - Length ≥ 150 cm

2. **Heavy Package Detection**
   - A package is considered **heavy** if:
     - Mass ≥ 20 kg

3. **Stack Assignment**
   - **STANDARD**: Package is neither bulky nor heavy
   - **SPECIAL**: Package is either bulky OR heavy (but not both)
   - **REJECTED**: Package is both bulky AND heavy

### Algorithm Flow

```
1. Calculate package volume (width × height × length)
2. Check if bulky: volume >= 1M OR any dimension >= 150cm
3. Check if heavy: mass >= 20kg
4. Classify:
   - If bulky AND heavy → REJECTED
   - Else if bulky OR heavy → SPECIAL
   - Else → STANDARD
```

## How to Run the Code

### Prerequisites
- Python 3.6 or higher

### Running the Tests

```bash
python package_sorter.py
```

This will:
1. Execute the comprehensive test suite (14 test cases)
2. Display example classifications with detailed output

### Using the Function in Your Code

```python
from package_sorter import sort

# Example: Classify a package
result = sort(width=100, height=100, length=100, mass=15)
print(result)  # Output: "SPECIAL" (bulky by volume)
```

## Edge Cases Handled

### 1. Exact Threshold Values
- **Volume = 1,000,000 cm³**: Correctly classified as bulky
- **Dimension = 150 cm**: Correctly classified as bulky
- **Mass = 20 kg**: Correctly classified as heavy

### 2. Just Below Thresholds
- **Volume = 999,999 cm³**: Not bulky
- **Dimension = 149 cm**: Not bulky
- **Mass = 19.9 kg**: Not heavy

### 3. Multiple Bulky Conditions
- If a package meets multiple bulky criteria (e.g., large volume AND large dimension), it's still classified as bulky (no double-counting)

### 4. Low Volume but Large Dimension
- **Example**: 151 × 1 × 1 cm (volume = 151 cm³)
- Despite low volume, classified as bulky due to single dimension ≥ 150 cm

### 5. High Volume but Small Dimensions
- **Example**: 100 × 100 × 100 cm (volume = 1,000,000 cm³)
- All dimensions < 150 cm, but bulky due to volume threshold

### 6. Extreme Values
- **Tiny packages**: 1 × 1 × 1 cm, 0.1 kg → STANDARD
- **Massive packages**: 200 × 200 × 200 cm, 50 kg → REJECTED

### 7. Floating Point Values
- Handles decimal values for dimensions and mass
- **Example**: 19.9 kg is not heavy, 20.0 kg is heavy

## Test Coverage

The solution includes 14 comprehensive test cases covering:
- ✓ Standard packages (not bulky, not heavy)
- ✓ Bulky by volume (exactly at and above threshold)
- ✓ Bulky by width, height, and length individually
- ✓ Heavy but not bulky
- ✓ Very heavy but not bulky
- ✓ Bulky and heavy (rejected)
- ✓ Edge cases at threshold boundaries
- ✓ Extreme minimum and maximum values

## Code Quality Features

- **Clear Comments**: Each section is well-documented
- **Ternary Operators**: Used as required by specifications
- **Named Constants**: Thresholds defined as constants for maintainability
- **Type Hints**: Function signature includes parameter types
- **Comprehensive Docstrings**: Function documentation follows best practices
- **Test Suite**: Automated tests with clear pass/fail indicators
- **Professional Structure**: Clean, production-ready code organization

## Example Output

```
Running Package Sorter Tests...
==================================================
✓ Test 1 Passed: Small, light package → STANDARD
✓ Test 2 Passed: Bulky by volume (exactly 1M cm³) → SPECIAL
✓ Test 3 Passed: Bulky by volume (>1M cm³) → SPECIAL
✓ Test 4 Passed: Bulky by width (150 cm) → SPECIAL
✓ Test 5 Passed: Bulky by height (150 cm) → SPECIAL
✓ Test 6 Passed: Bulky by length (150 cm) → SPECIAL
✓ Test 7 Passed: Heavy (exactly 20 kg) but not bulky → SPECIAL
✓ Test 8 Passed: Very heavy (30 kg) but not bulky → SPECIAL
✓ Test 9 Passed: Bulky by volume AND heavy → REJECTED
✓ Test 10 Passed: Bulky by dimension AND heavy → REJECTED
✓ Test 11 Passed: Just under bulky thresholds → STANDARD
✓ Test 12 Passed: Just under heavy threshold (19.9 kg) → STANDARD
✓ Test 13 Passed: Tiny package → STANDARD
✓ Test 14 Passed: Large dimension but low volume → SPECIAL
==================================================
✓ All tests passed successfully!
```

## Technical Implementation Notes

- **Ternary operators** are used for boolean assignments as required
- **Clear variable naming** improves code readability
- **Separation of concerns**: Detection logic separated from classification logic
- **Extensibility**: Easy to modify thresholds or add new classifications
- **Performance**: O(1) time complexity - constant time classification

## Author

Mirza Baig
