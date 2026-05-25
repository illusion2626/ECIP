import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
PARAM_A = np.array([[0.9]])  # State transition matrix
PARAM_B = np.array([[0.5]])  # Control input matrix
PARAM_C = np.array([[1.0]])  # Observation matrix

NUM_STEPS = 50
INITIAL_TRUE_X = 2.0
INITIAL_PRED_X = 0.0
OUTPUT_FILENAME = 'ex2_3.png'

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
y_measured[0] = PARAM_C[0, 0] * x_true[0] + measurement_noise[0]

for t in range(1, NUM_STEPS):
    x_true[t] = PARAM_A[0, 0] * x_true[t-1] + PARAM_B[0, 0] * control_input[t] + process_noise[t]
    y_measured[t] = PARAM_C[0, 0] * x_true[t] + measurement_noise[t]

# --- Exercise 2: State Prediction Step ---
# Equation: x_hat(t|t-1) = A * x_hat(t-1|t-1) + B * u(t)
x_pred = np.zeros(NUM_STEPS)
x_pred[0] = INITIAL_PRED_X 

for t in range(1, NUM_STEPS):
    x_pred[t] = PARAM_A[0, 0] * x_pred[t-1] + PARAM_B[0, 0] * control_input[t]

# --- Exercise 3: Innovation Computation ---
# Equation: innovation = y(t) - C * x_hat(t|t-1)
innovation = np.zeros(NUM_STEPS)

for t in range(NUM_STEPS):
    innovation[t] = y_measured[t] - PARAM_C[0, 0] * x_pred[t]

# --- Plotting & Formatting ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Subplot 1: Exercise 2 (Prediction Evaluation)
ax1.plot(time_steps, x_true, 'b-', label='True State', linewidth=2)
ax1.plot(time_steps, x_pred, 'r--', label='Predicted State (Open-Loop)', linewidth=2)
ax1.set_title('Exercise 2: Prediction Step')
ax1.set_xlabel('Time step (t)')
ax1.set_ylabel('State Value')
ax1.grid(True)
ax1.legend()

# Subplot 2: Exercise 3 (Innovation Error Tracking)
ax2.plot(time_steps, innovation, 'g-', label='Innovation', linewidth=2)
ax2.axhline(0, color='black', linestyle='--', linewidth=1)
ax2.set_title('Exercise 3: Innovation')
ax2.set_xlabel('Time step (t)')
ax2.set_ylabel('Innovation Value')
ax2.grid(True)
ax2.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()