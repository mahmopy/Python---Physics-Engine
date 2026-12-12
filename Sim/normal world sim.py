import time

from Core.Classes import Body
from Core.Classes import Vector3
from Core.Core import updater
from Core.Core import addPhysics

earth = Body("world", Vector3(0, 0, 0), Vector3(0, 0, 0), 6.371e6, 5.972e24, Vector3(0, 0, 0))
satellite = Body("satellite" ,Vector3(6.771e6, 0, 0), Vector3(0, 7670, 0), 10, 420000, Vector3(0, 0, 0))
bodyList = [earth, satellite]
deltaTime = 1

for i in range(6000):
    transporterList = [addPhysics(earth, bodyList, deltaTime), addPhysics(satellite, bodyList, deltaTime)]
    updater(bodyList, transporterList)
    print(satellite.position.x, satellite.position.y, satellite.position.z)
    print("--------------------------------------------------------------------")
    time.sleep(0.005)