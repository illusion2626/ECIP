import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
T_STEPS = 30
PARAM_A, PARAM_B, PARAM_C = 1, 1, 1
CONTROL_INPUT = 1      # u
INITIAL_TRUE_X = 0     # x0
INITIAL_PRED_X = 0     # x_hat(0|0)
INITIAL_COV = 1        # P(0|0)

# Noise variances
PROCESS_NOISE_VAR = 0.01  # Q
MEASURE_NOISE_VAR = 0.5   # R
OUTPUT_FILENAME = 'ex4.png'

# Seed set for reproducibility
np.random.seed(42)

# --- Data Generation & Filter Initialization ---
x_true = np.zeros(T_STEPS)
y_measured = np.zeros(T_STEPS)
x_hat = np.zeros(T_STEPS)     
P_history = np.zeros(T_STEPS) 
K_history = np.zeros(T_STEPS) 

curr_x_true = INITIAL_TRUE_X
curr_x_hat = INITIAL_PRED_X     
curr_P = INITIAL_COV         

# --- Kalman Filter Loop ---
for t in range(T_STEPS):
    # Reality simulation
    x_true[t] = curr_x_true
    v_t = np.random.normal(0, np.sqrt(MEASURE_NOISE_VAR))
    y_measured[t] = PARAM_C * curr_x_true + v_t
    
    # State evolution update for next interval
    w_t = np.random.normal(0, np.sqrt(PROCESS_NOISE_VAR))
    curr_x_true = PARAM_A * curr_x_true + PARAM_B * CONTROL_INPUT + w_t    
    
    # Time Update (Predict)
    x_pred = PARAM_A * curr_x_hat + PARAM_B * CONTROL_INPUT
    P_pred = PARAM_A * curr_P * PARAM_A + PROCESS_NOISE_VAR

    # Measurement Update (Correct)
    K = P_pred * PARAM_C * (1.0 / (PARAM_C * P_pred * PARAM_C + MEASURE_NOISE_VAR))
    curr_x_hat = x_pred + K * (y_measured[t] - PARAM_C * x_pred)
    curr_P = (1 - K * PARAM_C) * P_pred
    
    # Store metrics
    x_hat[t] = curr_x_hat
    P_history[t] = curr_P
    K_history[t] = K

# --- Plotting & Formatting ---
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))

# Subplot 1: State Estimation
ax1.plot(x_true, 'b-', label='True State', linewidth=2)
ax1.scatter(range(T_STEPS), y_measured, color='r', alpha=0.3, s=20, label='Noisy Measurement')
ax1.plot(x_hat, 'g--o', markersize=4, label='Kalman Estimate')
ax1.set_title('Full Kalman Filter: State Estimation')
ax1.grid(True)
ax1.legend()

# Subplot 2: Kalman Gain Convergence
ax2.plot(K_history, color='purple', label='Kalman Gain (K)')
ax2.set_title('Kalman Gain over Time')
ax2.set_ylabel('Gain Value')
ax2.grid(True)
ax2.legend()

# Subplot 3: Covariance Certainty Tracking
ax3.plot(P_history, color='orange', label='Error Covariance (P)')
ax3.set_title('Estimation Covariance (Certainty)')
ax3.set_xlabel('Time Step')
ax3.set_ylabel('P value')
ax3.grid(True)
ax3.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME)
plt.show()