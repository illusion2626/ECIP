import matplotlib.pyplot as plt
import numpy as np

# --- 1. CONFIGURATION & SETUP ---
N_STEPS = 50
NOISE_MEAN = 0
NOISE_STD = 2

# Seed set for reproducibility
np.random.seed(42) 

# --- 2. DATA GENERATION ---
# Simulate the true state: x(t+1) = x(t) + 1
x_state = np.zeros(N_STEPS)
for t in range(N_STEPS - 1):
    x_state[t+1] = x_state[t] + 1

# Generate Gaussian noise and create noisy observations: y(t) = x(t) + noise
noise = np.random.normal(NOISE_MEAN, NOISE_STD, N_STEPS)
y_observations = x_state + noise

# --- 3. PLOTTING & FORMATTING ---
# Using the object-oriented subplots interface for a cleaner structure
fig, ax = plt.subplots(figsize=(8, 5))

# Plotting data (Matplotlib automatically infers x-axis indices if range() is omitted)
ax.plot(x_state, 'b-o', label='True State x(t)', markersize=4)
ax.scatter(range(N_STEPS), y_observations, color='r', label='Noisy Observations y(t)', marker='x', zorder=5)

# Axis labels, title, and styling
ax.set_xlabel('Time step (t)')
ax.set_ylabel('Value')
ax.set_title('True State vs. Noisy Observations')
ax.grid(True)
ax.legend()

# --- 4. SAVE OUTPUT ---
plt.tight_layout()
plt.savefig('true_vs_noisy.png')