import random
import matplotlib.pyplot as plt

# --- Setup & Parameters ---
TRANSITIONS = {
    'A': {'A': 0.0, 'B': 0.4, 'C': 0.6},
    'B': {'A': 0.5, 'B': 0.5, 'C': 0.0},
    'C': {'A': 0.2, 'B': 0.2, 'C': 0.6}
}

WEIGHTS = {
    'A': 1.5,
    'B': 2.0,
    'C': 3.3
}

STEPS = 15
INITIAL_POP = 0.5

print("\n" + "="*50)
print(" MARKOV CHAIN POPULATION SIMULATION (15 STEPS)")
print("="*50)
print(f"Initial Population: x_0 = {INITIAL_POP}\n")

# --- Simulation Execution ---
current_state = 'A'
sequence_S = []
population_history = [INITIAL_POP]

# Run Markov Machine and map states to population growth
x_state = INITIAL_POP

for i in range(STEPS):
    sequence_S.append(current_state)
    r_factor = WEIGHTS[current_state]
    
    # Calculate next year's population using the discrete logistic map
    x_next = r_factor * x_state * (1 - x_state)
    population_history.append(x_next)
    
    print(f"Step {i+1:2d} | State: {current_state} | r: {r_factor:3.1f} | Population (x): {x_next:.6f}")
    
    # Process transition for the next time step
    next_states = list(TRANSITIONS[current_state].keys())
    probs = list(TRANSITIONS[current_state].values())
    current_state = random.choices(next_states, weights=probs, k=1)[0]
    
    # Update state value for the next loop
    x_state = x_next

print("="*50 + "\n")