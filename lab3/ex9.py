import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
N_SAMPLES = 10000
OUTPUT_FILENAME = 'conditional_probability.png'

# Seed set for reproducibility
np.random.seed(42) 

# --- Data Generation & Analysis ---
x_data = np.random.normal(0, 1, N_SAMPLES)
y_data = 0.7 * x_data + np.random.normal(0, 0.714, N_SAMPLES) # Positively correlated variables

# Define boolean events
event_A = x_data > 0
event_B = y_data > 0

# Calculate unconditional, joint, and conditional probabilities
p_A = np.mean(event_A)
p_B = np.mean(event_B)
p_A_and_B = np.mean(event_A & event_B) 
p_A_given_B = p_A_and_B / p_B

# Print analytical metrics to console
print(f"P(A): {p_A:.4f}")
print(f"P(B): {p_B:.4f}")
print(f"P(A and B): {p_A_and_B:.4f}")
print(f"P(A | B): {p_A_given_B:.4f}")

# --- Plotting & Formatting ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Subplot 1: Scatter Distribution of Quadrants
neither_mask = ~(event_A | event_B)
ax1.scatter(x_data[neither_mask], y_data[neither_mask], alpha=0.1, color='gray', label='Neither')
ax1.scatter(x_data[event_A & ~event_B], y_data[event_A & ~event_B], alpha=0.2, color='blue', label='A only (X>0)')
ax1.scatter(x_data[~event_A & event_B], y_data[~event_A & event_B], alpha=0.2, color='green', label='B only (Y>0)')
ax1.scatter(x_data[event_A & event_B], y_data[event_A & event_B], alpha=0.3, color='red', label='A and B (X>0 & Y>0)')

# Subplot 1 Formatting
ax1.axvline(0, color='black', linestyle='--', linewidth=1)
ax1.axhline(0, color='black', linestyle='--', linewidth=1)
ax1.set_title('Scatter Plot of Simulated Events')
ax1.set_xlabel('Variable X')
ax1.set_ylabel('Variable Y')
ax1.legend()

# Subplot 2: Probability Bar Evaluation
labels = ['P(A)', 'P(B)', 'P(A and B)', 'P(A | B)']
prob_values = [p_A, p_B, p_A_and_B, p_A_given_B]
bar_colors = ['blue', 'green', 'red', 'purple']

ax2.bar(labels, prob_values, color=bar_colors, edgecolor='black', alpha=0.7)

# Append raw text metrics above individual tracking bars
for i, val in enumerate(prob_values):
    ax2.text(i, val + 0.02, f"{val:.3f}", ha='center', fontweight='bold')

# Subplot 2 Formatting
ax2.set_ylim(0, 1.1) 
ax2.set_title('Estimated Probabilities')
ax2.set_ylabel('Probability')

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()