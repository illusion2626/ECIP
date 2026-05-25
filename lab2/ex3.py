import matplotlib.pyplot as plt
import numpy as np

# --- Setup & Parameters ---
R_VALUES = [2, 2.5, 1, 1.2, 3.1, 0.5, 4, 4.4, 3, 2, 9, 2.8, 1.9, 1.5, 1.4, 7, 3.8, 8]
CAPACITY = 100  # K
INITIAL_POP = 5  # P0

# --- Exercise 1: Multi-Grid Simulation ---
t_eval = np.linspace(0, 10, 100)
fig1, axes = plt.subplots(6, 3, figsize=(15, 20))
axes = axes.flatten()

for idx, r in enumerate(R_VALUES):
    # Calculate population using the continuous logistic model
    population = CAPACITY / (1 + ((CAPACITY - INITIAL_POP) / INITIAL_POP) * np.exp(-r * t_eval))
    
    # Plotting each subplot
    axes[idx].plot(t_eval, population, 'b-', linewidth=2)
    axes[idx].axhline(CAPACITY, color='r', linestyle='--', alpha=0.7)
    axes[idx].set_title(f'Simulation with r = {r}', fontsize=12)
    axes[idx].set_xlabel('Time (t)')
    axes[idx].set_ylabel('Population Size (P)')
    axes[idx].grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('all_r_simulations.png', dpi=150)
plt.close()
print("Exercise 1 Complete: Saved 'all_r_simulations.png'")

# --- Exercise 2: Population Across Years ---
years = np.arange(len(R_VALUES) + 1)
p_yearly = [INITIAL_POP]

for r in R_VALUES:
    p_prev = p_yearly[-1]
    # Calculate next year's population 
    p_next = CAPACITY / (1 + ((CAPACITY - p_prev) / p_prev) * np.exp(-r * 1))
    p_yearly.append(p_next)

growth_yearly = np.diff(p_yearly)

# Plotting Exercise 2
fig2, ax2 = plt.subplots(figsize=(10, 5))
ax2.plot(years, p_yearly, 'g-o', linewidth=2, label='Total Population Size')
ax2.bar(years[1:], growth_yearly, color='orange', alpha=0.6, label='Yearly Growth (New Additions)')
ax2.axhline(CAPACITY, color='r', linestyle='--', label=f'Carrying Capacity (K={CAPACITY})')

ax2.set_title('Population Fate Over 17 Years with Variable r Factors', fontsize=14)
ax2.set_xlabel('Year', fontsize=12)
ax2.set_ylabel('Population / Growth Size', fontsize=12)
ax2.set_xticks(years)
ax2.grid(True, linestyle=':', alpha=0.7)
ax2.legend(loc='center right')

plt.tight_layout()
plt.savefig('variable_r_simulation.png', dpi=300, bbox_inches='tight')
plt.close()

# --- Output text ---
print("Exercise 2 Complete: Saved 'variable_r_simulation.png'")
print(f"\n--- ANSWER TO EXERCISE 2 ---")
print(f"By the 17th year, the total population size is: {p_yearly[17]:.2f}")
print(f"Therefore, the growth DURING the 17th year is: {growth_yearly[16]:.2f}")