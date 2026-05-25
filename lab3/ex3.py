import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
N_SAMPLES = 1000
THEORETICAL_MEAN = 0.5
OUTPUT_FILENAME = 'output2_with_means.png'

# Seed set for reproducibility
np.random.seed(42) 

# --- Data Generation & Computation ---
x_data = np.random.uniform(0, 1, N_SAMPLES)
sample_mean = np.mean(x_data)

# Print comparison metrics to console
print(f"Sample Mean: {sample_mean:.4f}")
print(f"Theoretical Mean: {THEORETICAL_MEAN:.4f}")
print(f"Difference: {abs(sample_mean - THEORETICAL_MEAN):.4f}")

# --- Plotting & Formatting ---
fig, ax = plt.subplots()

# Render distribution histogram
ax.hist(x_data, bins=20, color='lightgreen', edgecolor='black')

# Add vertical marker lines for evaluation
ax.axvline(sample_mean, color='r', linestyle='--', linewidth=2, label=f'Sample Mean ({sample_mean:.4f})')
ax.axvline(THEORETICAL_MEAN, color='b', linestyle='-', linewidth=2, label=f'Theoretical Mean ({THEORETICAL_MEAN})')

# Axis styling
ax.set_title('Histogram of X ~ Uniform(0, 1)')
ax.set_xlabel('Value of X')
ax.set_ylabel('Frequency')
ax.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()