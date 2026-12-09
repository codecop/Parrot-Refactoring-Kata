"""Characterization tests for the Parrot kata.

These tests record what the code does TODAY (before refactoring).
They must pass before and after every refactoring.
"""
import pytest

from parrot import Parrot, ParrotType


# ---------- European parrot ----------

@pytest.mark.parametrize("coconuts, voltage, nailed", [
    (0, 0, False),
    (5, 0, False),
    (0, 3, False),
    (0, 0, True),
    (10, 4, True),
])
def test_european_speed_ignores_other_fields(coconuts, voltage, nailed):
    parrot = Parrot(ParrotType.EUROPEAN, coconuts, voltage, nailed)
    assert parrot.speed() == 12.0


@pytest.mark.parametrize("coconuts, voltage, nailed", [
    (0, 0, False),
    (5, 4, True),
])
def test_european_cry_ignores_other_fields(coconuts, voltage, nailed):
    parrot = Parrot(ParrotType.EUROPEAN, coconuts, voltage, nailed)
    assert parrot.cry() == "Sqoork!"


# ---------- African parrot ----------

@pytest.mark.parametrize("coconuts, expected", [
    (0, 12.0),
    (1, 3.0),
    (2, 0.0),    # 12 - 18 would be negative, so it is clamped to 0
    (10, 0.0),
])
def test_african_speed_depends_on_coconuts(coconuts, expected):
    parrot = Parrot(ParrotType.AFRICAN, coconuts, 0, False)
    assert parrot.speed() == expected


def test_african_speed_ignores_voltage_and_nailed():
    parrot = Parrot(ParrotType.AFRICAN, 1, 4, True)
    assert parrot.speed() == 3.0


def test_african_cry_ignores_other_fields():
    parrot = Parrot(ParrotType.AFRICAN, 5, 4, True)
    assert parrot.cry() == "Sqaark!"


# ---------- Norwegian Blue parrot ----------

@pytest.mark.parametrize("voltage, expected", [
    (0, 0.0),
    (0.5, 6.0),
    (1, 12.0),
    (1.5, 18.0),
    (2, 24.0),
    (3, 24.0),    # capped at the maximum speed
    (-1, -12.0),  # negative voltage is NOT clamped (current behavior)
])
def test_norwegian_blue_speed_depends_on_voltage(voltage, expected):
    parrot = Parrot(ParrotType.NORWEGIAN_BLUE, 0, voltage, False)
    assert parrot.speed() == expected


@pytest.mark.parametrize("voltage", [0, 1.5, 4, -1])
def test_norwegian_blue_nailed_speed_is_always_zero(voltage):
    parrot = Parrot(ParrotType.NORWEGIAN_BLUE, 0, voltage, True)
    assert parrot.speed() == 0


def test_norwegian_blue_speed_ignores_coconuts():
    parrot = Parrot(ParrotType.NORWEGIAN_BLUE, 9, 1, False)
    assert parrot.speed() == 12.0


@pytest.mark.parametrize("voltage, nailed, expected", [
    (4, False, "Bzzzzzz"),
    (4, True, "Bzzzzzz"),     # nailed does not change the cry
    (0.1, False, "Bzzzzzz"),
    (0, False, "..."),
    (-1, False, "..."),
])
def test_norwegian_blue_cry(voltage, nailed, expected):
    parrot = Parrot(ParrotType.NORWEGIAN_BLUE, 0, voltage, nailed)
    assert parrot.cry() == expected
