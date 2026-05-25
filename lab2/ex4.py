import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
GROWTH_RATE = 4.0   # r
INITIAL_POPS = [0.1, 0.5, 1.0, 2.0]
ITERATIONS = 15
OUTPUT_FILE = 'r4_experiments.png'

print("\n" + "="*60)
print(f" EXPERIMENT REPORT: DISCRETE LOGISTIC MAP (r = {GROWTH_RATE})")
print("="*60)

# --- Simulation & Plotting ---
fig, ax = plt.subplots(figsize=(10, 6))

for x0 in INITIAL_POPS:
    x_state = x0
    history = [x_state]
    
    # Run the discrete logistic map equation: x_{n+1} = r * x_n * (1 - x_n)
    for _ in range(ITERATIONS):
        x_state = GROWTH_RATE * x_state * (1 - x_state)
        history.append(x_state)
        
    print(f"\n>>> EXPERIMENT 1: Initial Population Ratio (x0) = {x0}")
    print(f"First 4 generations: {[round(val, 4) for val in history[:4]]} ...")
    
    # Text observations for each scenario
    if x0 == 0.1:
        print("OBSERVATION: The population survives but enters a state of completely deterministic chaos. It fluctuates wildly between 0 and 1 without ever settling into a repeating sequence.")
        ax.plot(history, '-o', label=f'x0 = {x0}')
    elif x0 == 0.5:
        print("OBSERVATION: The population instantly multiplies to the absolute maximum carrying capacity (1.0) in the very first generation. Because the environment is completely exhausted, the population crashes to exactly 0 (extinction) in the second generation.")
        ax.plot(history, '-o', label=f'x0 = {x0}')
    elif x0 == 1.0:
        print("OBSERVATION: The population starts already at the maximum carrying capacity. With no room for growth and maximum environmental pressure, it immediately crashes to 0 (extinction) in the very next generation.")
        ax.plot(history, '-o', label=f'x0 = {x0}')
    elif x0 == 2.0:
        print("OBSERVATION: Starting at double the carrying capacity breaks the physical logic of the model (a ratio > 1.0). The mathematics rapidly diverge to negative infinity. Biologically, this represents an instant, catastrophic collapse due to massive overpopulation.")
        # Clamp values so they don't break the graph scale
        plot_history = [max(min(val, 1.2), -0.2) for val in history]
        ax.plot(plot_history, '--', color='purple', label=f'x0 = {x0} (Diverges to -∞)')

# --- Plot Formatting ---
ax.set_title(f'Logistic Map Experiments at Full Chaos (r = {GROWTH_RATE})', fontsize=14)
ax.set_xlabel('Generation (n)', fontsize=12)
ax.set_ylabel('Population Ratio (x)', fontsize=12)
ax.set_ylim(-0.25, 1.25)

ax.axhline(0, color='black', linewidth=1)
ax.axhline(1, color='r', linestyle=':', label='Carrying Capacity (1.0)')
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend(loc='upper right')

# --- Save Output ---
plt.tight_layout()
plt.savefig(OUTPUT_FILE, dpi=300, bbox_inches='tight')
plt.close()

print("\n" + "="*60)
print(f"[SUCCESS] Visual plot saved to your folder as '{OUTPUT_FILE}'")
print("="*60 + "\n")