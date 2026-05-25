import numpy as np

# --- Setup & Parameters ---
SENSOR_READINGS = [21, 22, 23, 24]

# --- Processing Logic ---
def calibrate_sensor(readings):
    """
    Computes the best-fit constant temperature from a list of readings.
    """
    y_array = np.array(readings)
    
    # Compute x that best fits the data (the arithmetic mean)
    x_optimal = np.mean(y_array)
    
    return x_optimal

# --- Execution & Output ---
calibrated_temp = calibrate_sensor(SENSOR_READINGS)

print(f"Sensor Readings (y): {SENSOR_READINGS}")
print(f"Best-fit True Temperature (x): {calibrated_temp}°C")