from enum import Enum

BASE_SPEED = 12.0
LOAD_FACTOR = 9.0
MAX_SPEED = 24.0

class ParrotType(Enum):
    EUROPEAN = 1
    AFRICAN = 2
    NORWEGIAN_BLUE = 3

class Parrot:
    def speed(self):
        raise NotImplementedError

    def cry(self):
        raise NotImplementedError

    def _base_speed(self):
        return BASE_SPEED

class EuropeanParrot(Parrot):
    def speed(self):
        return self._base_speed()

    def cry(self):
        return "Sqoork!"

class AfricanParrot(Parrot):
    def __init__(self, number_of_coconuts):
        self._number_of_coconuts = number_of_coconuts

    def speed(self):
        return max(0, self._base_speed() - LOAD_FACTOR * self._number_of_coconuts)

    def cry(self):
        return "Sqaark!"

class NorwegianBlueParrot(Parrot):
    def __init__(self, voltage, nailed):
        self._voltage = voltage
        self._nailed = nailed

    def speed(self):
        if self._nailed:
            return 0
        return min(MAX_SPEED, self._voltage * self._base_speed())

    def cry(self):
        return "Bzzzzzz" if self._voltage > 0 else "..."

class ParrotFactory:
    @staticmethod
    def create(type_of_parrot, number_of_coconuts, voltage, nailed):
        if type_of_parrot == ParrotType.EUROPEAN:
            return EuropeanParrot()
        if type_of_parrot == ParrotType.AFRICAN:
            return AfricanParrot(number_of_coconuts)
        if type_of_parrot == ParrotType.NORWEGIAN_BLUE:
            return NorwegianBlueParrot(voltage, nailed)
        raise ValueError("should be unreachable")
