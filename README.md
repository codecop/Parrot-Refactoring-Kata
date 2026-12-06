\# SCD-Group-6-Refactoring



\## Project Description

Refactoring of the Parrot legacy code (Python) from the Parrot Refactoring Kata.

Focus: Replace Type Code with Polymorphism. External behavior is preserved

and verified by characterization tests.



\## How to Run

cd Python

python -m pip install -r requirements.txt

python -m pytest



\## Group Members

| Name | Roll No |

|------|---------|

| Fatima Imran(Group Leader) | (SWEN241101058) |

| Khansa Iftikhar| (SWEN241101082) |

| Fatima Bilal | (SWEN241101067) |

| Wajiha Arfat | (SWEN241101086) |

| Atika Tariq | (SWEN241101056) |


## Changelog


### v1.0.0
- docs: baseline analysis, UML diagrams, smells table corrected (#2)
- refactor: replaced magic numbers with named constants (#3)
- refactor: extracted _norwegian_blue_speed() from speed() (#4)
- refactor: replaced type code with subclasses (#5)
- refactor: replaced conditionals with polymorphism, added factory (#6)
