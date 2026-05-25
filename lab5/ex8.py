import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
PARAM_A, PARAM_C = 0.9, 1.0
VAR_Q, VAR_R = 0.01, 0.04

NUM_STEPS = 50
INITIAL_COV = 1.0
OUTPUT_FILENAME = 'ex8_covariance_analysis.png'

# --- Covariance Propagation ---
time_steps = np.arange(NUM_STEPS)
p_predicted = np.zeros(NUM_STEPS)
p_updated = np.zeros(NUM_STEPS)

# Initial uncertainty condition
cov_p = INITIAL_COV
p_updated[0] = cov_p

for t in range(1, NUM_STEPS):
    # Time Update (Predict Covariance)
    p_pri = PARAM_A * cov_p * PARAM_A + VAR_Q
    p_predicted[t] = p_pri
    
    # Measurement Update (Correct Covariance via Kalman Gain)
    k_gain = (p_pri * PARAM_C) / (PARAM_C * p_pri * PARAM_C + VAR_R) 
    cov_p = (1 - k_gain * PARAM_C) * p_pri
    p_updated[t] = cov_p

# --- Plotting & Formatting ---
fig, ax = plt.subplots(figsize=(10, 6))

# Plot apriori and aposteriori error covariance trajectories
ax.plot(time_steps[1:], p_predicted[1:], 'r--', label='$P(t|t-1)$ (predicted)', linewidth=2)
ax.plot(time_steps[1:], p_updated[1:], 'b-', label='$P(t|t)$ (updated)', linewidth=2)

# Axis styling
ax.set_title('Exercise 8: Covariance Analysis')
ax.set_xlabel('Time step (t)')
ax.set_ylabel('Error Covariance')
ax.grid(True)
ax.legend()

# --- Save & Show Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILENAME, dpi=300, bbox_inches='tight')
plt.show()