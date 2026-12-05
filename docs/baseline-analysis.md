# Baseline Analysis (Parrot, Python)

## Code Smells

| # | Code Smell | Where | Fowler Refactoring |
|---|---|---|---|
| 1 | Magic Numbers (12.0, 9.0, 24.0) | helper methods | Replace Magic Literal |
| 2 | Mixed logic of all types in one method | speed() | Extract Function (Extract Method) |
| 3 | Long Parameter List with unused dummy values |`__init__` | Replace Constructor with Factory Function |
| 4 | Type Code (Primitive Obsession) | ParrotType, _type | Replace Type Code with Subclasses |
| 5 | Repeated Switches | speed(), cry() | Replace Conditional with Polymorphism |
| 6 | Temporary Field | coconuts, voltage, nailed | Push Down Field |

## Characterization Tests

File: Python/test_parrot.py (11 existing tests)

They cover speed() and cry() for all three parrot types.
They must pass before and after every refactoring.
