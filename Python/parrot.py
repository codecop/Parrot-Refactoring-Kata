from abc import ABC, abstractmethod
from enum import Enum

BASE_SPEED = 12.0
LOAD_FACTOR = 9.0
MAX_SPEED = 24.0


class ParrotType(Enum):
    EUROPEAN = 1
    AFRICAN = 2
    NORWEGIAN_BLUE = 3


class Parrot(ABC):

    def __init__(self, type_of_parrot, number_of_coconuts, voltage, nailed):
        self._type = type_of_parrot
        self._number_of_coconuts = number_of_coconuts
        self._voltage = voltage
        self._nailed = nailed

    @abstractmethod
    def speed(self):
        pass

    @abstractmethod
    def cry(self):
        pass

    def _load_factor(self):
        return LOAD_FACTOR

    def _base_speed(self):
        return BASE_SPEED


class EuropeanParrot(Parrot):

    def __init__(self, number_of_coconuts=0, voltage=0, nailed=False):
        super().__init__(ParrotType.EUROPEAN, number_of_coconuts, voltage, nailed)

    def speed(self):
        return self._base_speed()

    def cry(self):
        return "Sqoork!"


class AfricanParrot(Parrot):

    def __init__(self, number_of_coconuts=0, voltage=0, nailed=False):
        super().__init__(ParrotType.AFRICAN, number_of_coconuts, voltage, nailed)

    def speed(self):
        return max(0, self._base_speed() - self._load_factor() * self._number_of_coconuts)

    def cry(self):
        return "Sqaark!"


class NorwegianBlueParrot(Parrot):

    def __init__(self, number_of_coconuts=0, voltage=0, nailed=False):
        super().__init__(ParrotType.NORWEGIAN_BLUE, number_of_coconuts, voltage, nailed)

    def speed(self):
        return 0 if self._nailed else self._compute_base_speed_for_voltage(self._voltage)

    def cry(self):
        return "Bzzzzzz" if self._voltage > 0 else "..."

    def _compute_base_speed_for_voltage(self, voltage):
        return min([MAX_SPEED, voltage * self._base_speed()])


def create_parrot(type_of_parrot, number_of_coconuts=0, voltage=0, nailed=False):
    parrot_classes = {
        ParrotType.EUROPEAN: EuropeanParrot,
        ParrotType.AFRICAN: AfricanParrot,
        ParrotType.NORWEGIAN_BLUE: NorwegianBlueParrot,
    }
    return parrot_classes[type_of_parrot](number_of_coconuts, voltage, nailed)
