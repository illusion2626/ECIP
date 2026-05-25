import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
TRUE_X = 10
N_MEASUREMENTS = 1000
OUTPUT_FILENAME = 'measurements_with_noise.png'

# Seed set for reproducibility
np.random.seed(42) 

# --- Data Generation ---
noise = np.random.normal(loc=0.0, scale=1.0, size=N_MEASUREMENTS) 
y_measurements = TRUE_X + noise

# --- Plotting & Formatting ---
fig, ax = plt.subplots(figsize=(10, 5))

# Plot experimental points and true baseline
ax.plot(y_measurements, marker='o', linestyle='', markersize=4, alpha=0.5, color='purple', label='Noisy Measurements (y)')
ax.axhline(TRUE_X, color='r', linewidth=3, label=f'True Value (x={TRUE_X})')

# Axis styling
ax.set_title('Simulation of Noisy Measurements over Time')
ax.set_xlabel('Measurement Index (e.g., Time step)')
ax.set_ylabel('Measured Value')
ax.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()