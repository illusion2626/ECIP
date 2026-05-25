import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
T_STEPS = 30
PARAM_A, PARAM_B, PARAM_C = 1, 1, 1
CONTROL_INPUT = 1      # u
INITIAL_STATE = 0      # x0

PROCESS_NOISE_STD = 0.5   
MEASURE_NOISE_STD = 1.0   
OUTPUT_FILENAME = 'ex1.png'

# --- Simulation Logic ---
x_true = np.zeros(T_STEPS)
y_measured = np.zeros(T_STEPS)
current_x = INITIAL_STATE

for t in range(T_STEPS):
    # Store true state
    x_true[t] = current_x
    
    # Generate measurement noise and calculate observed output: y(t) = C*x(t) + v(t)
    v_t = np.random.normal(0, MEASURE_NOISE_STD)
    y_measured[t] = PARAM_C * current_x + v_t
    
    # Generate process noise and transition to next state: x(t+1) = A*x(t) + B*u + w(t)
    w_t = np.random.normal(0, PROCESS_NOISE_STD)
    current_x = PARAM_A * current_x + PARAM_B * CONTROL_INPUT + w_t

# --- Plotting & Formatting ---
fig, ax = plt.subplots(figsize=(10, 6))

# Plot state trajectory and observation points
ax.plot(x_true, 'b-', label='True State (x)', linewidth=2)
ax.scatter(range(T_STEPS), y_measured, color='r', label='Measured Output (y)', alpha=0.6)

# Axis styling
ax.set_title('Simple Linear Dynamic System')
ax.set_xlabel('Time Step (t)')
ax.set_ylabel('Value')
ax.grid(True, linestyle='--', alpha=0.7)
ax.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME)
plt.show()