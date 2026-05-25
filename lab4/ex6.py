import numpy as np

# --- Setup & Parameters ---
ERRORS_DATA = np.array([-1, 2, -2])

# --- Processing & Error Evaluation ---
# Compute metrics: Sum of Squared Errors (SSE) and Sum of Absolute Errors (SAE)
squared_error = np.sum(ERRORS_DATA**2)
absolute_error = np.sum(np.abs(ERRORS_DATA))

# --- Output Results ---
print(f"Errors: {ERRORS_DATA}")
print(f"Squared Error (SSE): {squared_error}")
print(f"Absolute Error (SAE): {absolute_error}")

# Analytical breakdown
print("\n--- Comparison Breakdown ---")
print(f"Individual Absolute Errors: {np.abs(ERRORS_DATA)}")
print(f"Individual Squared Errors:  {ERRORS_DATA**2}")