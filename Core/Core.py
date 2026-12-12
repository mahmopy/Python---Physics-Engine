import math

from .Classes import Body
from .Classes import Force
from .Classes import Vector3
from .Classes import FrameTransporter

def addPhysics(body: Body, bodyList: list[Body], delta_time: float):
    forces = []
    for otherBody in bodyList:
        #This code calculates the force of between two objects
        if otherBody is body: continue
        distanceF = distance(otherBody.position, body.position)
        gC = 6.674 * 10**-11
        forceBetweenTwoObj = gC * otherBody.mass * body.mass / distanceF**2
        direction = Vector3((otherBody.position.x - body.position.x) / distanceF, (otherBody.position.y - body.position.y) / distanceF, (otherBody.position.z - body.position.z) / distanceF)
        forces.append(Force(forceBetweenTwoObj, direction))

    additionForce = additionForces(forces)
    Acceleration = additionForce / body.mass
    return FrameTransporter(additionVectors(body.velocity, Acceleration, delta_time), additionVectors(body.position, body.velocity, delta_time), body.name)

def updater(bodyList: list[Body], FTList: list[FrameTransporter]):
    for fT in FTList:
        for body in bodyList:
            if (body.name == fT.bodyName):
                body.velocity = fT.newVelocity
                body.position = fT.newPosition

def distance(a, b):
    return math.sqrt(
        (a.x - b.x)**2 +
        (a.y - b.y)**2 +
        (a.z - b.z)**2
    )

def additionForces(list: []):
    #This function calculates the R (resultant vector)
    additionVector3: Vector3 = Vector3(0, 0, 0)

    for force in list:
        magForce = Vector3(force.force * force.direction.x, force.force * force.direction.y, force.force * force.direction.z)
        additionVector3 = Vector3(additionVector3.x + magForce.x, additionVector3.y + magForce.y, additionVector3.z + magForce.z)

    newForceMag = math.sqrt(additionVector3.x**2 + additionVector3.y**2 + additionVector3.z**2)
    newForceDir = additionVector3 / newForceMag
    return Force(newForceMag, newForceDir)

def additionVectors(a: Vector3, b:Vector3, dt: float):
    return Vector3(a.x + b.x * dt, a.y + b.y * dt, a.z + b.z * dt)
