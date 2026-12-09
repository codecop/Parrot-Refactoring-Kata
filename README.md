# SCD-Group-6-Refactoring

## Project Description
Refactoring of the Parrot legacy code (Python). We replace type codes with
polymorphism, remove magic numbers and long conditionals, while keeping the
external behavior the same. All changes are managed with Git feature branches
and Pull Requests.

Original kata: [emilybache/Parrot-Refactoring-Kata](https://github.com/emilybache/Parrot-Refactoring-Kata)

## How to Run
Requires Python 3.10 or newer.

```
cd Python
pip install pytest
python -m pytest
```

## Group Members
| Name | Roll No |
|------|---------|
| (Ayesha Sajid) | (SWEN241102015) |
| (Husna liaquat) | (SWEN241102063) |
| (khadija-tul-kubra) | (SWEN241102012) |
| (Samra Batool) | (SWEN241102013) |
| (Nisbat Fatima) | (SWEN241102051) |
| (Amna Batool) | (SWEN241102043) |
| (Alizey Fatema) | (SWEN241102022) |
| (Umme Habiba) | (SWEN241102068) |

## Changelog
### v1.0.0
- Replaced magic numbers with named constants
- Extracted speed calculations into separate methods
- Introduced ParrotFactory to create parrots
- Replaced type code with EuropeanParrot, AfricanParrot and NorwegianBlueParrot
