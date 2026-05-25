import numpy as np

# --- Setup & Parameters ---
SENSOR1_DATA = [1, 2]
SENSOR2_DATA = [2, 4]

# --- Processing & Independence Evaluation ---
# Stack sensor profiles as columns into Matrix A
design_matrix_A = np.column_stack([SENSOR1_DATA, SENSOR2_DATA])

# Compute structural dimensions and rank properties
num_columns = design_matrix_A.shape[1]
matrix_rank = np.linalg.matrix_rank(design_matrix_A)
is_linearly_independent = (matrix_rank == num_columns)

# --- Output Results ---
print("Matrix A:")
print(design_matrix_A)
print(f"\nMatrix Rank: {matrix_rank}")
print(f"Number of Columns: {num_columns}")
print(f"Are the columns linearly independent? {is_linearly_independent}")

# Failure breakdown
print("\n--- Why the system fails ---")
print("The system fails because the columns of Matrix A are linearly dependent.")
print("Sensor 2 is simply a scalar multiple of Sensor 1 (Sensor2 = 2 * Sensor1).")
print("Because they provide redundant information, the matrix is singular (rank 1 instead of 2).")
print("In linear algebra terms, A^T A is not invertible, meaning standard least squares cannot find a unique solution.")