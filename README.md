# Linear Regression from Scratch (Pure Python)
## Project Overview

This project implements linear regression algorithms entirely from first principles, without using any external numerical libraries such as NumPy, pandas, or scikit-learn.

It demonstrates both:

1. Simple Linear Regression — fitting a straight line through 2D data points

2. Multiple Linear Regression — fitting a hyperplane to data with multiple predictors

All mathematical operations — from averages and sums to matrix inversion — are implemented manually using core Python lists and loops.

# File Structure
## 1️⃣ least_squares.py — Simple Linear Regression

**a. Implements the least squares method for a single independent variable.**

Functions least_squares(xy) Computes regression coefficients b₁ (slope) and b₀ (intercept).

Uses the standard least squares formulas:

![slope intercept formula](images/regression.PNG)

Returns the fitted line and statistical metrics by calling assess_accuracy.

**b. assess_accuracy(b1, b0, bottom, xy, avgy)**

Calculates model diagnostics including:

1. R² — coefficient of determination

![r2](images/r2.PNG)

3. Standard Error of b₁

![se](images/se.PNG)

4. t-statistic

![t](images/t.PNG)

5. p-value — approximate two-tailed probability using the standard normal CDF

6. 95% confidence interval check — whether 0 lies within ±2·SE around b₁

7. Significance test at the 0.01 level

Returns a detailed dictionary with all computed metrics.

Example Output

y = 0.8x + 1.4

```
{
  'b1': 0.8,
  'b0': 1.4,
  'SE_b1': 0.173,
  't': 4.62,
  'p_value': 0.004,
  'significant_0.01': True,
  '95 percent interval of confedence contains 0': False,
  'r2': 0.85
}
```

## 2️⃣ multiple_regression.py – Multiple Linear Regression (Matrix Form)

Implements the general form of linear regression using matrix algebra.

Mathematical Basis

The regression coefficients are found via the Normal Equation:
![r2](images/predicted.PNG)

Where:

a. X — matrix of input features (with a column of ones for the intercept)

b. y — column vector of target outputs

c. 𝛽 — vector of regression coefficients

The predicted relationship is:

          **y​=β0 ​+ β1​x1 ​+ β2​x2 + ⋯ + βn​xn​**

### Functions:

1. transpose(x): Implements manual matrix transposition.

2. inverse_simple(A)
   
      a. Performs Gauss–Jordan elimination to invert a square matrix.
            
      b. Appends an identity matrix to the right and transforms [A | I] → [I | A⁻¹].
            
      c. **NOTE: inverse_simple assumes matrices are invertible; singular matrices will raise an error.**

4. vectorsum(x, y): Element-wise addition of two vectors.

5. scale(x, y): Multiplies a vector by a scalar.

6. mmult(x1, x2): Full matrix multiplication implementation using repeated scaling and summation.

7. multiple_regression(X)

      a. Separates the last column of the dataset as output y.
      
      b. Adds a bias column of 1’s to X.
      
      c. Computes normal equation

**example input**

```
data = [
    [1, 3, 10],
    [2, 5, 14],
    [3, 7, 18],
    [4, 10, 25],
    [5, 13, 30],
]
```
**example output**

y = 3.9142857142857144 + 0.45714285714285713x1 + 1.8571428571428572x2

### Key Concepts Implemented

1. Manual computation of means, variances, and covariances.

2. Derivation of regression coefficients using least squares.

3. Implementation of the Normal Equation with pure matrix math.

4. Matrix transposition, multiplication, scaling, and inversion by hand.

5. Evaluation metrics: R², Standard Error, t-test, p-value, and confidence intervals.

### Requirements
Python 3.x
No external libraries required

