import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
T_STEPS = 50
R_STABLE = 2.8   
R_CHAOTIC = 3.8  

N_POINTS = 10000
ITERATIONS = 1000
LAST_POINTS = 100 
ONSET_OF_CHAOS = 3.56995

# --- Time Series Simulation ---
t_steps = np.arange(T_STEPS)
pop_stable = np.zeros(T_STEPS)
pop_chaotic = np.zeros(T_STEPS)
pop_stable[0] = 0.05
pop_chaotic[0] = 0.05

# Discrete logistic map: x_{n+1} = r * x_n * (1 - x_n)
for i in range(1, T_STEPS):
    pop_stable[i] = R_STABLE * pop_stable[i-1] * (1 - pop_stable[i-1])
    pop_chaotic[i] = R_CHAOTIC * pop_chaotic[i-1] * (1 - pop_chaotic[i-1])

# --- Plot 1: Time Series ---
fig1, ax1 = plt.subplots(figsize=(10, 5))

ax1.plot(t_steps, pop_stable, 'b-o', label=f'Stable (r = {R_STABLE})', alpha=0.7)
ax1.plot(t_steps, pop_chaotic, 'r-x', label=f'Chaotic (r = {R_CHAOTIC})', alpha=0.7)

ax1.set_title('Discrete Logistic Growth: Stable vs Chaotic Population Fate', fontsize=14)
ax1.set_xlabel('Time Step / Generation (n)', fontsize=12)
ax1.set_ylabel('Population Ratio (x)', fontsize=12)
ax1.legend(loc='upper right')
ax1.grid(True, linestyle=':', alpha=0.7)

plt.tight_layout()
plt.savefig('logistic_chaos_timeseries.png', dpi=300, bbox_inches='tight')
plt.close()
print("Saved 'logistic_chaos_timeseries.png'")

# --- Bifurcation Simulation & Plot 2 ---
r_values = np.linspace(2.5, 4.0, N_POINTS)
x_state = 1e-5 * np.ones(N_POINTS)

fig2, ax2 = plt.subplots(figsize=(10, 6))

for i in range(ITERATIONS):
    x_state = r_values * x_state * (1 - x_state)
    # Plot only the steady-state points after convergence
    if i >= (ITERATIONS - LAST_POINTS):
        ax2.plot(r_values, x_state, ',k', alpha=0.25)

ax2.set_xlim(2.5, 4.0)
ax2.set_title("Bifurcation Diagram: Finding the Edge of Chaos", fontsize=14)
ax2.set_xlabel("Growth Rate (r)", fontsize=12)
ax2.set_ylabel("Steady-State Population Ratio (x)", fontsize=12)
ax2.axvline(x=ONSET_OF_CHAOS, color='r', linestyle='--', label=f'Onset of Chaos (r ≈ {ONSET_OF_CHAOS})')
ax2.legend(loc='upper left')

plt.tight_layout()
plt.savefig('chaos_bifurcation.png', dpi=300, bbox_inches='tight')
plt.close()
print("Saved 'chaos_bifurcation.png'")