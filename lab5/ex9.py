import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
TIME_DELTA = 1  # dt
NUM_STEPS = 50
OUTPUT_FILENAME = 'ex9_pos_vel_estimation.png'

# State space configuration matrices
PARAM_A = np.array([[1, TIME_DELTA], [0, 1]])  # State transition matrix
PARAM_C = np.array([[1, 0]])             # Observation matrix
VAR_Q = np.array([[0.01, 0], [0, 0.01]])   # Process noise covariance
VAR_R = np.array([[1.0]])                  # Measurement noise covariance
IDENTITY_I = np.eye(2) 

# Seed set for reproducibility
np.random.seed(42) 

# --- Data Generation ---
time_steps = np.arange(NUM_STEPS)
x_true = np.zeros((2, NUM_STEPS))
y_measured = np.zeros(NUM_STEPS)

# Initial conditions: [position = 0, velocity = 2]
x_true[:, 0] = [0, 2] 

# Generate true path with multivariate normal process noise
for t in range(1, NUM_STEPS):
    process_noise = np.random.multivariate_normal([0, 0], VAR_Q)
    x_true[:, t] = PARAM_A @ x_true[:, t-1] + process_noise 

# Generate measurement data with standard normal noise
measurement_noise = np.random.normal(0, np.sqrt(VAR_R[0, 0]), NUM_STEPS)
for t in range(NUM_STEPS):
    y_measured[t] = PARAM_C @ x_true[:, t] + measurement_noise[t]

# --- 2D Kalman Filter Tracking ---
x_est = np.zeros((2, NUM_STEPS))
x_est[:, 0] = [0, 0]  # Flawed initial guess (zero velocity)
cov_P = np.array([[10, 0], [0, 10]]) 

for t in range(1, NUM_STEPS):
    # Time Update (Predict)
    x_pri = PARAM_A @ x_est[:, t-1]
    p_pri = PARAM_A @ cov_P @ PARAM_A.T + VAR_Q
    
    # Measurement Update (Correct)
    k_gain = p_pri @ PARAM_C.T @ np.linalg.inv(PARAM_C @ p_pri @ PARAM_C.T + VAR_R) 
    innovation = np.array([y_measured[t]]) - PARAM_C @ x_pri
    
    x_est[:, t] = x_pri + k_gain @ innovation
    cov_P = (IDENTITY_I - k_gain @ PARAM_C) @ p_pri

# --- Plotting & Formatting ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Subplot 1: Position Tracking Performance
ax1.plot(time_steps, x_true[0, :], 'b-', label='True Position', linewidth=2)
ax1.plot(time_steps, x_est[0, :], 'r--', label='Estimated Position', linewidth=2)
ax1.scatter(time_steps, y_measured, color='gray', s=15, alpha=0.5, label='Noisy Measurements')
ax1.set_title('Exercise 9: Position Estimation')
ax1.set_xlabel('Time step (t)')
ax1.set_ylabel('Position')
ax1.grid(True)
ax1.legend()

# Subplot 2: Hidden State Velocity Estimation
ax2.plot(time_steps, x_true[1, :], 'g-', label='True Velocity', linewidth=2)
ax2.plot(time_steps, x_est[1, :], 'x--', color='orange', linestyle='--', linewidth=2, label='Estimated Velocity')
ax2.set_title('Exercise 9: Velocity Estimation')
ax2.set_xlabel('Time step (t)')
ax2.set_ylabel('Velocity')
ax2.grid(True)
ax2.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()