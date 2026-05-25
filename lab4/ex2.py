import numpy as np

# --- Setup & Parameters ---
TIME_DATA = np.array([1, 2, 3])
HUMIDITY_DATA = np.array([40, 42, 45])

# --- Processing & Least Squares Estimation ---
# Build Design Matrix A (features column and intercept column of ones)
design_matrix_A = np.vstack([TIME_DATA, np.ones(len(TIME_DATA))]).T
target_vector_y = HUMIDITY_DATA

# Solve the linear system Aw = y for parameters w = [a, b]^T using least squares
weights, residuals, rank, singular_values = np.linalg.lstsq(design_matrix_A, target_vector_y, rcond=None)
slope_a, intercept_b = weights

# --- Output Results ---
print("Matrix A:")
print(design_matrix_A)
print("\nVector y:")
print(target_vector_y)
print("\nLeast Squares Solution:")
print(f"a = {slope_a:.2f}")
print(f"b = {intercept_b:.2f}")
print(f"Model: y = {slope_a:.2f}x + {intercept_b:.2f}")