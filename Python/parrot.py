from enum import Enum

BASE_SPEED = 12.0
LOAD_FACTOR = 9.0
MAX_SPEED = 24.0

class ParrotType(Enum):
    EUROPEAN = 1
    AFRICAN = 2
    NORWEGIAN_BLUE = 3


class Parrot:

    def __init__(self, type_of_parrot, number_of_coconuts, voltage, nailed):
        self._type = type_of_parrot
        self._number_of_coconuts = number_of_coconuts
        self._voltage = voltage
        self._nailed = nailed

    def speed(self):
        match self._type:
            case ParrotType.EUROPEAN:
                return self._base_speed()
            case ParrotType.AFRICAN:
                return max(0, self._base_speed() - self._load_factor() * self._number_of_coconuts)
            case ParrotType.NORWEGIAN_BLUE:
                return self._norwegian_blue_speed()

    def cry(self):
        match self._type:
            case ParrotType.EUROPEAN:
                return "Sqoork!"
            case ParrotType.AFRICAN:
                return "Sqaark!"
            case ParrotType.NORWEGIAN_BLUE:
                return "Bzzzzzz" if self._voltage > 0 else "..."

    def _norwegian_blue_speed(self):
        return 0 if self._nailed else self._compute_base_speed_for_voltage(self._voltage)
        
    def _compute_base_speed_for_voltage(self, voltage):
        return min([MAX_SPEED, voltage * self._base_speed()])

    def _load_factor(self):
        return LOAD_FACTOR

    def _base_speed(self):
        return BASE_SPEED

class EuropeanParrot(Parrot):

    def __init__(self, number_of_coconuts=0, voltage=0, nailed=False):
        super().__init__(ParrotType.EUROPEAN, number_of_coconuts, voltage, nailed)

class AfricanParrot(Parrot):

    def __init__(self, number_of_coconuts=0, voltage=0, nailed=False):
        super().__init__(ParrotType.AFRICAN, number_of_coconuts, voltage, nailed)

class NorwegianBlueParrot(Parrot):

    def __init__(self, number_of_coconuts=0, voltage=0, nailed=False):
        super().__init__(ParrotType.NORWEGIAN_BLUE, number_of_coconuts, voltage, nailed)
