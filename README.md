#README — Linear Regression from Scratch (Pure Python)

##Project Overview

This project implements **linear regression algorithms entirely from first principles**, without using any external numerical libraries (like NumPy, pandas, or scikit-learn).

It demonstrates both:

- **Simple Linear Regression** — fitting a straight line through 2D data points.  
- **Multiple Linear Regression** — fitting a hyperplane to data with multiple predictors.

All mathematical operations — from averages and sums to matrix inversion — are implemented manually using core Python lists and loops.

---

## File Structure

###`least_squares.py` – Simple Linear Regression

Implements the least squares method for a single independent variable.

#### **Functions**

**`least_squares(xy)`**  
Computes regression coefficients **b₁ (slope)** and **b₀ (intercept)**.

Uses the standard least squares formulas:

\[
b_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}
\]
\[
b_0 = \bar{y} - b_1 \bar{x}
\]

Returns the fitted line and statistical metrics by calling `assess_accuracy`.

---

**`assess_accuracy(b1, b0, bottom, xy, avgy)`**

Calculates several model diagnostics:

- **R² — coefficient of determination:**
  \[
  R^2 = 1 - \frac{RSS}{TSS}
  \]

- **Standard Error of b₁:**
  \[
  SE(b_1) = \sqrt{\frac{RSS / (n - 2)}{\sum (x_i - \bar{x})^2}}
  \]

- **t-statistic:**
  \[
  t = \frac{b_1}{SE(b_1)}
  \]

- **p-value** — approximate two-tailed probability using the standard normal CDF.  
- **95% confidence interval check** — whether 0 lies within ±2·SE around b₁.  
- Determines if the slope is statistically significant at the 0.01 level.

Returns a detailed dictionary containing all metrics.

---

#### **Example Output**
y = 0.8x + 1.4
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


---

###`multiple_regression.py` – Multiple Linear Regression (Matrix Form)

Implements the general form of linear regression using matrix algebra.

#### **Mathematical Basis**

The regression coefficients are found via the **Normal Equation**:

\[
\beta = (X^T X)^{-1} X^T y
\]

Where:

- **X** — matrix of input features (with a column of ones for the intercept)  
- **y** — column vector of target outputs  
- **β** — vector of regression coefficients  

The predicted relationship is:

\[
\hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_n x_n
\]

---

#### **Functions**

- **`transpose(x)`**  
  Implements manual matrix transposition.

- **`inverse_simple(A)`**  
  Performs Gauss–Jordan elimination to invert a square matrix.  
  Appends an identity matrix to the right and transforms `[A | I] → [I | A⁻¹]`.

- **`vectorsum(x, y)`**  
  Element-wise addition of two vectors.

- **`scale(x, y)`**  
  Multiplies a vector by a scalar.

- **`mmult(x1, x2)`**  
  Full matrix multiplication implementation using repeated scaling and summation.

- **`multiple_regression(X)`**  
  Separates the last column of the dataset as output `y`.  
  Adds a bias column of 1’s to `X`.  
  Computes:
  \[
  \beta = (X^T X)^{-1} X^T y
  \]
  Builds a readable regression equation string.

---

#### **Example**

**Input:**
```python
data = [
    [1, 3, 10],
    [2, 5, 14],
    [3, 7, 18],
    [4, 10, 25],
    [5, 13, 30],
]

**Output:**
y = 3.9142857142857144 + 0.45714285714285713x1 + 1.8571428571428572x2

**Key Concepts Implemented**

Manual computation of means, variances, and covariances

Derivation of regression coefficients using least squares

Implementation of the Normal Equation with pure matrix math

Matrix transposition, multiplication, scaling, and inversion by hand

Evaluation metrics: R², Standard Error, t-test, p-value, and confidence intervals


**Requirements**

Python 3.x

No external libraries required (only math module)

**Notes**

inverse_simple assumes the matrix is invertible; for singular matrices, results may fail.
For numerical stability, real-world regression should use NumPy or scikit-learn,
but this code demonstrates the full mathematical core manually.
