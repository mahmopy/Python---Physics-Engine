import string


class Vector3:
    x: float
    y: float
    z: float
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def __truediv__(self, other):
        return Vector3(self.x / other, self.y / other, self.z / other)

    def __mul__(self, other):
        return Vector3(
            self.x * other,
            self.y * other,
            self.z * other
        )

    def __rmul__(self, other):
        self.x = self.x * other
        self.y = self.y * other
        self.z = self.z * other

class Force:
    force: float
    direction: Vector3
    def __init__(self, force: float, direction: Vector3):
        self.force = force
        self.direction = direction

    def __truediv__(self, other):
        return Vector3(
            self.force * self.direction.x / other,
            self.force * self.direction.y / other,
            self.force * self.direction.z / other
        )

class Body:
    name: string
    position: Vector3
    velocity: Vector3
    halfDiameter: float
    mass: float
    spin: Vector3

    def __init__(self, name: string, position: Vector3, velocity: Vector3, halfDiameter: float, mass: float, spin: Vector3):
        self.name = name
        self.position = position
        self.mass = mass
        self.velocity = velocity
        self.spin = spin
        self.halfDiameter = halfDiameter

class FrameTransporter:
    bodyName: string
    newVelocity: Vector3
    newPosition: Vector3
    def __init__(self, newVelocity: Vector3, newPosition: Vector3, bodyName: string):
        self.newVelocity = newVelocity
        self.newPosition = newPosition
        self.bodyName = bodyName