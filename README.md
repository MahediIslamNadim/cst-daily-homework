# CST Daily Homework

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Program](https://img.shields.io/badge/Diploma-CST-blue)

Daily homework, lab practice, exam preparation, and study notes for the **Computer Science & Technology (CST) Diploma**. Organized by day, subject, and exam topic across Python, C programming, ESP8266/IoT, Basic Electronics, Linux, Web Development, and Physics/Chemistry fundamentals.

## Contents Index

### Daily Practice Folders
| Folder | Subjects Covered |
| :--- | :--- |
| [`day-01/`](./day-01/) | C Programming, ESP8266 (IoT), Linux, Python, Web |
| [`day-02/`](./day-02/) | Python, C Programming |
| [`exam/`](./exam/) | Basic Electronics ([`Basic_Electronic/`](./exam/Basic_Electronic/)), Python ([`python/`](./exam/python/)) |
| [`tests/`](./tests/) | Automated `unittest` suite for Python exercises |

### Standalone Study Notes
| File | Topic |
| :--- | :--- |
| [`Quantum-Number-Q1.md`](./Quantum-Number-Q1.md) | Quantum Number study note & question breakdown |
| [`s+d.md`](./s+d.md) | Structured subject notes |

## Repository Structure

```text
cst-daily-homework/
├── day-01/
│   ├──  c-programming/
│   ├── ESP8266/
│   ├── linux/
│   ├── python/
│   └── web/
├── day-02/
│   ├── c-programming/
│   └── PYTHON/
├── exam/
│   ├── Basic_Electronic/
│   └── python/
├── tests/
│   └── test_exercises.py
├── Quantum-Number-Q1.md
├── s+d.md
├── .gitignore
├── LICENSE
└── README.md
```

## How to Run & Test

```bash
git clone https://github.com/MahediIslamNadim/cst-daily-homework.git
cd cst-daily-homework
```

### Run Python Exercises & Unit Tests
```bash
python3 day-01/python/Calculator.py
python3 day-02/PYTHON/python_code.py
python3 -m unittest discover -s tests -v
```

### Compile & Run C Exercises
```bash
gcc -Wall -Wextra "day-01/ c-programming/Hello_CST.c" -o hello_cst && ./hello_cst
gcc -Wall -Wextra day-02/c-programming/ChomeWork.c -o day2_hw && ./day2_hw
```

## References

- [W3Schools Python](https://www.w3schools.com/python/)
- CST Diploma course materials and personal notes

## Author & License

Maintained by **Mahedi Islam Nadim**. Licensed under the MIT License — see [LICENSE](./LICENSE) for details.
