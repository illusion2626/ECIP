import matplotlib.pyplot as plt
import numpy as np

def simulate_system(n_steps):
    """Simulates the state evolution."""
    x = np.zeros(n_steps)
    for t in range(n_steps - 1):
        x[t+1] = x[t] + 1
    return x

def plot_and_save(data, filename='true_state.png'):
    """Handles all the plotting logic."""
    plt.figure(figsize=(8, 5))
    plt.plot(data, 'b-o', label='True State', markersize=4) # Combined linestyle/color/marker shortcut
    
    plt.title('Evolution of the True State: x(t+1) = x(t) + 1')
    plt.xlabel('Time step (t)')
    plt.ylabel('State x(t)')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename)

# Execution
if __name__ == "__main__":
    steps = 50
    state_history = simulate_system(steps)
    plot_and_save(state_history)