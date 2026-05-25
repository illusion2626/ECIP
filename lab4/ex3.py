import numpy as np

# --- Setup & Parameters ---
TIME_DATA = np.array([1, 2, 3])
HUMIDITY_DATA = np.array([40, 42, 45])

# --- Processing & Error Evaluation ---
# Build Design Matrix A and target vector y
design_matrix_A = np.vstack([TIME_DATA, np.ones(len(TIME_DATA))]).T
target_vector_y = HUMIDITY_DATA

# Compute parameters w = [a, b]^T using least squares
weights, _, _, _ = np.linalg.lstsq(design_matrix_A, target_vector_y, rcond=None)

# Compute predicted values: Ax
y_predicted = design_matrix_A @ weights 

# Compute residual vector: r = y - Ax
residuals_r = target_vector_y - y_predicted

# Calculate the sum of squared errors
squared_error = np.sum(residuals_r**2)

# --- Output Results ---
print(f"Predicted values (Ax): {y_predicted}")
print(f"Residuals (r): {residuals_r}")
print(f"Squared Error: {squared_error:.4f}")