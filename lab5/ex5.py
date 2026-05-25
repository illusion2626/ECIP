import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
PARAM_A = 0.9  # State transition scalar 
PARAM_B = 0.5  # Control input scalar
PARAM_C = 1.0  # Observation scalar

VAR_Q = 0.01   # Process noise variance 
VAR_R = 0.04   # Measurement noise variance 

NUM_STEPS = 50
INITIAL_TRUE_X = 2.0
INITIAL_GUESS = 0.0
INITIAL_COV = 1.0
OUTPUT_FILENAME = 'ex5_kalman_comparison.png'

# Seed set for reproducibility
np.random.seed(42) 

# --- Data Generation ---
time_steps = np.arange(NUM_STEPS)
control_input = np.sin(0.2 * time_steps) 
process_noise = np.random.normal(0, np.sqrt(VAR_Q), NUM_STEPS)
measurement_noise = np.random.normal(0, np.sqrt(VAR_R), NUM_STEPS)

x_true = np.zeros(NUM_STEPS)
y_measured = np.zeros(NUM_STEPS)

# Start true state at a offset to create an initial error for the filter to handle
x_true[0] = INITIAL_TRUE_X 
y_measured[0] = PARAM_C * x_true[0] + measurement_noise[0]

for t in range(1, NUM_STEPS):
    x_true[t] = PARAM_A * x_true[t-1] + PARAM_B * control_input[t] + process_noise[t]
    y_measured[t] = PARAM_C * x_true[t] + measurement_noise[t]

# --- Case 1: Open-Loop Prediction Only ---
x_pred_only = np.zeros(NUM_STEPS)
x_pred_only[0] = INITIAL_GUESS 

for t in range(1, NUM_STEPS):
    x_pred_only[t] = PARAM_A * x_pred_only[t-1] + PARAM_B * control_input[t]

# --- Case 2: Full Kalman Filter ---
x_kf = np.zeros(NUM_STEPS)
x_kf[0] = INITIAL_GUESS 
cov_P = INITIAL_COV        

for t in range(1, NUM_STEPS):
    # Time Update (Predict)
    x_priori = PARAM_A * x_kf[t-1] + PARAM_B * control_input[t]
    P_priori = PARAM_A * cov_P * PARAM_A + VAR_Q
    
    # Measurement Update (Correct)
    K_gain = (P_priori * PARAM_C) / (PARAM_C * P_priori * PARAM_C + VAR_R) 
    x_kf[t] = x_priori + K_gain * (y_measured[t] - PARAM_C * x_priori)
    cov_P = (1 - K_gain * PARAM_C) * P_priori

# --- Metrics Analysis ---
mse_pred_only = np.mean((x_true - x_pred_only)**2)
mse_kf = np.mean((x_true - x_kf)**2)

print(f"MSE - Prediction Only:    {mse_pred_only:.4f}")
print(f"MSE - Full Kalman Filter: {mse_kf:.4f}")

# --- Plotting & Formatting ---
fig, ax = plt.subplots(figsize=(10, 6))

# Plot state trajectories, filter approximations, and physical observations
ax.plot(time_steps, x_true, 'b-', label='True State $x(t)$', linewidth=2)
ax.plot(time_steps, x_pred_only, 'r--', label='Prediction Only (Case 1)', linewidth=2)
ax.plot(time_steps, x_kf, 'g-.', label='Full Kalman Filter (Case 2)', linewidth=2)
ax.scatter(time_steps, y_measured, color='gray', s=15, alpha=0.5, label='Noisy Measurements $y(t)$')

# Axis styling
ax.set_title('Exercise 5: Prediction Only vs Full Kalman Filter')
ax.set_xlabel('Time step ($t$)')
ax.set_ylabel('State Value')
ax.grid(True)
ax.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()