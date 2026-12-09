from parrot import ParrotFactory, ParrotType


# European Parrot Tests
def test_european_speed():
    parrot = ParrotFactory.create(ParrotType.EUROPEAN, 0, 0, False)
    assert parrot.speed() == 12.0


def test_european_cry():
    parrot = ParrotFactory.create(ParrotType.EUROPEAN, 0, 0, False)
    assert parrot.cry() == "Sqoork!"


# African Parrot Tests
def test_african_no_coconuts():
    parrot = ParrotFactory.create(ParrotType.AFRICAN, 0, 0, False)
    assert parrot.speed() == 12.0


def test_african_one_coconut():
    parrot = ParrotFactory.create(ParrotType.AFRICAN, 1, 0, False)
    assert parrot.speed() == 3.0


def test_african_two_coconuts():
    parrot = ParrotFactory.create(ParrotType.AFRICAN, 2, 0, False)
    assert parrot.speed() == 0


def test_african_cry():
    parrot = ParrotFactory.create(ParrotType.AFRICAN, 0, 0, False)
    assert parrot.cry() == "Sqaark!"


# Norwegian Blue Parrot Tests
def test_norwegian_blue_nailed():
    parrot = ParrotFactory.create(ParrotType.NORWEGIAN_BLUE, 0, 1.5, True)
    assert parrot.speed() == 0


def test_norwegian_blue_normal_speed():
    parrot = ParrotFactory.create(ParrotType.NORWEGIAN_BLUE, 0, 1.5, False)
    assert parrot.speed() == 18.0


def test_norwegian_blue_max_speed():
    parrot = ParrotFactory.create(ParrotType.NORWEGIAN_BLUE, 0, 4, False)
    assert parrot.speed() == 24.0


def test_norwegian_blue_cry_with_voltage():
    parrot = ParrotFactory.create(ParrotType.NORWEGIAN_BLUE, 0, 1.5, False)
    assert parrot.cry() == "Bzzzzzz"


def test_norwegian_blue_cry_without_voltage():
    parrot = ParrotFactory.create(ParrotType.NORWEGIAN_BLUE, 0, 0, False)
    assert parrot.cry() == "..."