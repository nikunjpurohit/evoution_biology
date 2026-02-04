import pybullet as p
import time
import pybullet_data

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
p.createConstraint(parentBodyUniqueId=robotId, parentLinkIndex=-1, childBodyUniqueId=-1, childLinkIndex=-1, jointType=p.JOINT_FIXED, jointAxis=[0,0,0], parentFramePosition=[0,0,0], childFramePosition=[0,0,0])


# Run the simulation for ~30 seconds
for i in range(30 * 240):  # 240 steps per second
    p.stepSimulation()
    time.sleep(1./240.)

# Disconnect after the loop
p.disconnect()
