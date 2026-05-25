import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
PARAM_A, PARAM_B, PARAM_C = 0.9, 0.5, 1.0
NUM_STEPS = 50
INITIAL_TRUE_X = 2.0
OUTPUT_FILENAME = 'ex6_ex7_covariance_effects.png'

# Fixed exploration parameters
Q_VALUES = [0.0001, 0.01, 1]
R_FIXED = 0.04

Q_FIXED = 0.01
R_VALUES = [0.01, 0.5, 5]

# Seed set for reproducibility
np.random.seed(42) 

# --- Data Generation ---
time_steps = np.arange(NUM_STEPS)
control_input = np.sin(0.2 * time_steps)
process_noise = np.random.normal(0, 0.1, NUM_STEPS)
measurement_noise = np.random.normal(0, 0.2, NUM_STEPS)

x_true = np.zeros(NUM_STEPS)
y_measured = np.zeros(NUM_STEPS)

x_true[0] = INITIAL_TRUE_X
y_measured[0] = PARAM_C * x_true[0] + measurement_noise[0]

for t in range(1, NUM_STEPS): 
    x_true[t] = PARAM_A * x_true[t-1] + PARAM_B * control_input[t] + process_noise[t]
    y_measured[t] = PARAM_C * x_true[t] + measurement_noise[t]

# --- Helper Functions ---
def run_kalman(q_val, r_val): 
    """Runs a standard 1D Kalman filter with customizable Q and R parameters."""
    x_kf = np.zeros(NUM_STEPS)
    cov_p = 1.0
    for t in range(1, NUM_STEPS):
        # Time Update (Predict)
        x_pri = PARAM_A * x_kf[t-1] + PARAM_B * control_input[t]
        p_pri = PARAM_A * cov_p * PARAM_A + q_val
        
        # Measurement Update (Correct)
        k_gain = (p_pri * PARAM_C) / (PARAM_C * p_pri * PARAM_C + r_val)
        x_kf[t] = x_pri + k_gain * (y_measured[t] - PARAM_C * x_pri)
        cov_p = (1 - k_gain * PARAM_C) * p_pri
    return x_kf

# --- Plotting & Formatting ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))

# Subplot 1: Exercise 6 (Varying Q)
ax1.plot(time_steps, x_true, 'k-', label='True State', linewidth=2)
ax1.scatter(time_steps, y_measured, color='gray', s=10, label='Measurements')
for q in Q_VALUES:
    x_est = run_kalman(q, R_FIXED)
    ax1.plot(time_steps, x_est, label=f'q={q}')
ax1.set_title('Exercise 6: Effect of Process Noise Covariance q')
ax1.grid(True)
ax1.legend()

# Subplot 2: Exercise 7 (Varying R)
ax2.plot(time_steps, x_true, 'k-', label='True State', linewidth=2)
ax2.scatter(time_steps, y_measured, color='gray', s=10, label='Measurements')
for r in R_VALUES:
    x_est = run_kalman(Q_FIXED, r)
    ax2.plot(time_steps, x_est, label=f'r={r}')
ax2.set_title('Exercise 7: Effect of Measurement Noise Covariance r')
ax2.grid(True)
ax2.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()