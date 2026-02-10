import numpy as np
import matplotlib.pyplot as plt

# Load your data
backLegSensorValues = np.load('data/backLegSensorValues.npy')
frontLegSensorValues = np.load('data/frontLegSensorValues.npy')

# Create a figure with 2 rows and 1 column
plt.figure(figsize=(10, 8))

# --- Top Plot: Back Leg ---
plt.subplot(2, 1, 1) # (rows, columns, panel number)
plt.plot(backLegSensorValues, label='Back Leg', color='blue', linewidth=2)
plt.title('Robot Sensor Data')
plt.ylabel('Touch Value (0 or 1)')
plt.legend(loc='upper right')
plt.grid(True, linestyle='--', alpha=0.6)

# --- Bottom Plot: Front Leg ---
plt.subplot(2, 1, 2)
plt.plot(frontLegSensorValues, label='Front Leg', color='red', linewidth=2)
plt.xlabel('Time Step (Iterations)')
plt.ylabel('Touch Value (0 or 1)')
plt.legend(loc='upper right')
plt.grid(True, linestyle='--', alpha=0.6)

# Adjust layout so labels don't overlap
plt.tight_layout()

# Display the charts
plt.show()