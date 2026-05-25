import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
TIME_DATA = np.array([1, 2, 3, 4, 5])
ENERGY_DATA = np.array([12, 23, 34, 46, 55]) 
OUTPUT_FILENAME = 'energy_model.png'

# --- Processing & Model Fitting ---
# Build Design Matrix A and fit linear model: Energy = slope * time + intercept
design_matrix_A = np.vstack([TIME_DATA, np.ones(len(TIME_DATA))]).T
weights, _, _, _ = np.linalg.lstsq(design_matrix_A, ENERGY_DATA, rcond=None)
slope, intercept = weights

# Print insights to console
print(f"Fitted Model: Energy = {slope:.2f} * Time + {intercept:.2f}")
print(f"Interpretation: The slope ({slope:.2f}) represents the energy consumption rate.")
print(f"This means the smart home consumes approximately {slope:.2f} units of energy per unit of time (e.g., kWh per hour).")

# --- Plotting & Formatting ---
fig, ax = plt.subplots()

# Display real data points alongside linear regression trendline
ax.scatter(TIME_DATA, ENERGY_DATA, color='b', label='Actual Energy Data')
ax.plot(TIME_DATA, slope * TIME_DATA + intercept, color='r', label=f'Linear Fit (y = {slope:.2f}x + {intercept:.2f})')

# Axis styling
ax.set_title("Smart Home Energy Consumption Over Time")
ax.set_xlabel("Time (Hours)")
ax.set_ylabel("Energy (kWh)")
ax.grid(True)
ax.legend()

# --- Save Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME)