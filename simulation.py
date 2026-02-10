import pybullet as p
import time
import pybullet_data
import pyrosim.pyrosim as pyrosim
import numpy as np

# Start PyBullet with GUI
physicsClient = p.connect(p.GUI)

# Hide the sidebar
p.configureDebugVisualizer(p.COV_ENABLE_GUI, 0)

# Tell PyBullet where to find URDF files 
p.setAdditionalSearchPath(pybullet_data.getDataPath())
# Add gravity
p.setGravity(0, 0, -9.8)

# Load a plane and a world
p.loadURDF("plane.urdf")
p.loadSDF("world.sdf")

# Load the robot and store its ID
robotId = p.loadURDF("body.urdf")


pyrosim.Prepare_To_Simulate(robotId)

backLegSensorValues = np.zeros(7200)
frontLegSensorValues = np.zeros(7200)
# Run the simulation for ~30 seconds
for i in range(8 * 240):  # 240 steps per second
    p.stepSimulation()
    backLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("BackLeg")
    frontLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("FrontLeg")
    
    print(backLegSensorValues[i], frontLegSensorValues[i])
    
    time.sleep(1./240.)

np.save('data/backLegSenso  rValues.npy', backLegSensorValues)
np.save('data/frontLegSensorValues.npy', frontLegSensorValues)
# Disconnect after the loop
p.disconnect()
