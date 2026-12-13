from enum import IntEnum

class CarType(IntEnum):
    big = 1
    medium = 2
    small = 3


class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.spaces  = [big, medium, small]


    def addCar(self, carType: CarType) -> bool:
        idx = carType - 1
        if self.spaces[idx] == 0:
            return False
        self.spaces[idx] -= 1
        return True