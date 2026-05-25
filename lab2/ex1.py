import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
GROWTH_RATE = 0.9       # r
CAPACITY = 100          # K
INITIAL_POP = 5         # P0

N_STEPS = 100
TIME_START, TIME_END = 0, 10
OUTPUT_FILENAME = 'logistic_growth_simulation.png'

# --- Simulation ---
# Create evenly spaced time points
t_steps = np.linspace(TIME_START, TIME_END, N_STEPS)

# Calculate population using the logistic equation
population = CAPACITY / (1 + ((CAPACITY - INITIAL_POP) / INITIAL_POP) * np.exp(-GROWTH_RATE * t_steps))

# --- Plotting ---
fig, ax = plt.subplots(figsize=(8, 5))

# Draw growth curve and carrying capacity ceiling
ax.plot(t_steps, population, 'b-', linewidth=2.5, label=f'Growth Rate (r) = {GROWTH_RATE}')
ax.axhline(y=CAPACITY, color='r', linestyle='--', label=f'Carrying Capacity (K) = {CAPACITY}')

# Plot formatting
ax.set_title('Logistic Population Growth Simulation', fontsize=14)
ax.set_xlabel('Time (t)', fontsize=12)
ax.set_ylabel('Population Size (P)', fontsize=12)
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend(loc='lower right')

# --- Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
print(f"Simulation complete! The plot has been saved as '{OUTPUT_FILENAME}' in your current folder.")

plt.show()