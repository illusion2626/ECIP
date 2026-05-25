import matplotlib.pyplot as plt
import numpy as np

# --- 1. CONFIGURATION & SETUP ---
N_STEPS = 150
TIME_START, TIME_END = 0, 10
NOISE_MEAN = 0
NOISE_STD_DEV = 0.4
WINDOW_SIZE = 7

# Seed set for reproducibility
np.random.seed(42) 

# --- 2. HELPER FUNCTIONS ---
def moving_average_estimator(observations, window_size):
    """
    Computes the moving average of a 1D array.
    Using np.convolve is an efficient way to apply this filter.
    """
    weights = np.ones(window_size) / window_size
    # 'valid' mode ensures we only compute averages where the window fully overlaps
    return np.convolve(observations, weights, mode='valid')

# --- 3. DATA GENERATION & ESTIMATION ---
# Generate true state and add Gaussian noise
t_steps = np.linspace(TIME_START, TIME_END, N_STEPS)
true_state = np.sin(t_steps)
noise = np.random.normal(NOISE_MEAN, NOISE_STD_DEV, size=true_state.shape)
noisy_observations = true_state + noise

# Process estimation
estimated_state = moving_average_estimator(noisy_observations, WINDOW_SIZE)

# Adjust time array to align with valid estimated points due to convolution mode
t_estimated = t_steps[WINDOW_SIZE - 1:]

# --- 4. PLOTTING & FORMATTING ---
fig, ax = plt.subplots(figsize=(10, 6))

# Plot lines and observations
ax.plot(t_steps, true_state, 'g-', label='True State', linewidth=2)
ax.scatter(t_steps, noisy_observations, color='r', label='Noisy Observations', alpha=0.5, marker='x')
ax.plot(t_estimated, estimated_state, 'b-', label=f'Estimated State (Window={WINDOW_SIZE})', linewidth=2.5)

# Plot formatting
ax.set_title('Moving Average Estimator')
ax.set_xlabel('Time (t)')
ax.set_ylabel('Amplitude')
ax.grid(True, linestyle='--', alpha=0.7)
ax.legend()

# --- 5. SAVE OUTPUT ---
plt.tight_layout()
plt.savefig('moving_average_est.png')