import pybullet as p
import time
import pybullet_data

# Start PyBullet with GUI
physicsClient = p.connect(p.GUI)

# Hide the sidebar
p.configureDebugVisualizer(p.COV_ENABLE_GUI, 0)

# Tell PyBullet where to find URDF files 
p.setAdditionalSearchPath(pybullet_data.getDataPath())

# Load a plane and a robot so you see something
p.loadURDF("plane.urdf")
p.loadURDF("r2d2.urdf", [0, 0, 1])

# Run the simulation for ~30 seconds
for i in range(30 * 240):  # 240 steps per second
    p.stepSimulation()
    time.sleep(1./240.)

# Disconnect after the loop
p.disconnect()
