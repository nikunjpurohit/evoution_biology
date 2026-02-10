import pyrosim.pyrosim as pyrosim


def create_world():
    pyrosim.Start_SDF("world.sdf")

    pyrosim.Send_Cube(name=f"Box", pos=[2,2,0.5], size=[1,1,1])

    pyrosim.End()



def create_robot():
    pyrosim.Start_URDF("body.urdf")

    # Bottom cube: Leg
    pyrosim.Send_Cube(name="FrontLeg", pos=[0,0,0.5], size=[1,1,1])   # spans z=0 → 1

    # Middle cube: Torso
    pyrosim.Send_Cube(name="Head", pos=[0,0.5,0.5], size=[1,1,1]) # spans z=1 → 2

    # Top cube: Head
    pyrosim.Send_Cube(name="BackLeg", pos=[0,0.5,-0.5], size=[1,1,1])  # spans z=2 → 3    # Joints: always at the touching interface
    pyrosim.Send_Joint(name="FrontLeg_Head", parent="FrontLeg", child="Head",
                       type="revolute", position=[0,0.5,1])
    pyrosim.Send_Joint(name="Head_BackLeg", parent="Head", child="BackLeg",
                       type="revolute", position=[0,1,0])
    

    pyrosim.End()

create_world()
create_robot()
