# Linear Regression from Scratch (Pure Python)
## Project Overview

This project implements linear regression algorithms entirely from first principles, without using any external numerical libraries such as NumPy, pandas, or scikit-learn.

It demonstrates both:

Simple Linear Regression — fitting a straight line through 2D data points

Multiple Linear Regression — fitting a hyperplane to data with multiple predictors

All mathematical operations — from averages and sums to matrix inversion — are implemented manually using core Python lists and loops.

# File Structure
## least_squares.py — Simple Linear Regression

Implements the least squares method for a single independent variable.

Functions least_squares(xy) Computes regression coefficients b₁ (slope) and b₀ (intercept).

Uses the standard least squares formulas:

!![alt text](images/resgression.png)

Returns the fitted line and statistical metrics by calling assess_accuracy.

assess_accuracy(b1, b0, bottom, xy, avgy)

Calculates model diagnostics including:

1. R² — coefficient of determination

2. Standard Error of b₁

3. t-statistic

4. p-value — approximate two-tailed probability using the standard normal CDF

5. 95% confidence interval check — whether 0 lies within ±2·SE around b₁

6. Significance test at the 0.01 level

Returns a detailed dictionary with all computed metrics.
