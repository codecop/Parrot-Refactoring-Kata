# Baseline Analysis - Parrot Refactoring Kata (Group 6)

## 1. What the legacy code does
`Python/parrot.py` models three kinds of parrot (European, African, Norwegian Blue).
Each parrot can report its `speed()` and its `cry()`. The kind of parrot is stored as a
`ParrotType` enum value, and both methods use a `match` statement on that value.

## 2. Code smells found

| # | Code smell | Where in `parrot.py` | Fowler refactoring to apply |
|---|------------|----------------------|-----------------------------|
| 1 | **Magic numbers** (`12.0`, `9.0`, `24.0` appear as bare values) | `_base_speed`, `_load_factor`, `_compute_base_speed_for_voltage` | Replace Magic Number with Symbolic Constant |
| 2 | **Switch statements on a type code** (behaviour chosen by `match self._type`) | `speed()`, `cry()` | Replace Type Code with Subclasses, then Replace Conditional with Polymorphism |
| 3 | **Duplicated conditional** (the same three-way switch appears twice, so a new parrot type means editing every method) | `speed()` and `cry()` | Replace Conditional with Polymorphism |
| 4 | **Poor naming / needless parameter** (`_compute_base_speed_for_voltage` takes `voltage` although the object already has it; the name is misleading) | `_compute_base_speed_for_voltage` | Rename Method, Remove Parameter |
| 5 | **Needless complexity** (`min([24.0, x])` builds a list just to take a minimum; `_load_factor()` and `_base_speed()` are methods that only return a constant) | `_compute_base_speed_for_voltage`, `_load_factor`, `_base_speed` | Substitute Algorithm, Inline Method (constants replace tiny methods) |
| 6 | **Irrelevant fields in one class** (a European parrot carries coconuts, voltage and nailed it never uses) | `__init__` | Push Down Field / Extract Subclass |
| 7 | **Missing default case** (an unknown type makes `speed()` and `cry()` silently return `None`) | `speed()`, `cry()` | Replace Conditional with Polymorphism (an abstract method makes this impossible) |

## 3. Refactoring plan (one feature branch each)

| Order | Branch | Smell | Technique |
|-------|--------|-------|-----------|
| 1 | `refactor/replace-magic-numbers` | 1 | Replace Magic Number with Symbolic Constant |
| 2 | `refactor/simplify-helper-methods` | 4, 5 | Rename Method, Remove Parameter, Substitute Algorithm, Inline Method |
| 3 | `refactor/replace-type-code-with-subclasses` | 2, 3, 7 | Replace Type Code with Subclasses, Replace Conditional with Polymorphism |
| 4 | `refactor/push-down-fields` | 6 | Push Down Field, factory method `Parrot.create()` |

## 4. Characterization tests
* `Python/test_parrot.py` - the 11 original tests.
* `Python/test_parrot_characterization.py` - 30 added test cases that record current behaviour,
  including edge cases: negative voltage is not clamped, a nailed parrot ignores voltage,
  African speed never goes below 0, and other fields are ignored by European parrots.

Baseline result before any refactoring: **41 passed**.
These tests must pass before and after every refactoring. They only use the public
interface `Parrot(type, coconuts, voltage, nailed)`, `speed()` and `cry()`, so the public
interface must stay the same.

## 5. Design models
* Before: `docs/before-uml.png`
* After (target): `docs/design-model.png`

![Before](before-uml.png)

![After](design-model.png)
