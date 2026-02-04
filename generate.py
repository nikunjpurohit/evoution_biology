import pyrosim.pyrosim as pyrosim

pyrosim.Start_SDF("boxes.sdf")

w = 1.0          # initial cube size
z = w / 2        # first cube center at half its height

for i in range(10):
    pyrosim.Send_Cube(name=f"Box{i}", pos=[0,0,z], size=[w,w,w])
    print(i, w, z)

    # shrink size by 90%
    w = w * 0.9

    # move z up by half of current cube + half of next cube
    znew = z + (w/2) + (w/2)
    z=znew
    

pyrosim.End()
