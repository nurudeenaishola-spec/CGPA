# University GPA & CGPA Calculator

[![Python](https://img.shields.io/badge/Python-3.6+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A command-line Python application built by **Ishola Nurudeen Adeola** to calculate a student's semester Grade Point Average (GPA), Cumulative Grade Point Average (CGPA), Target CGPA predictions, and university Class of Degree across both **5.0** and **4.0** grading scales.

## Features

- **5.0 & 4.0 Grading Scales:** Supports standard Nigerian university 5.0 grading as well as 4.0 grading scales, including decimal score handling.
- **Target CGPA Predictor:** Computes the exact semester GPA needed across planned credit units to hit a target CGPA (or reports the maximum achievable CGPA).
- **Cumulative GPA (CGPA) Precision:** Supports combining current semester results with either exact **previous total grade points** or **previous CGPA**.
- **Duplicate Course Detection & Input Validation:** Warns on duplicate course codes and rejects invalid numbers/blank inputs without crashing.
- **Automated Export & History:** Saves a sanitized `<Student_Name>_CGPA_Result.txt` slip and appends semester summaries to `cgpa_history.json`.

## Grading & Degree Classification Scale (5.0 Default)

| Score Range | Letter Grade | 5.0 Point | 4.0 Point |
| :--- | :---: | :---: | :---: |
| 70 – 100 | A | 5 | 4 |
| 60 – 69.9 | B | 4 | 3 |
| 50 – 59.9 | C | 3 | 2 |
| 45 – 49.9 | D | 2 | 1 |
| 40 – 44.9 | E | 1 | 0 (F) |
| 0 – 39.9 | F | 0 | 0 (F) |

## How to Run & Test

```bash
git clone https://github.com/nurudeenaishola-spec/CGPA.git
cd CGPA
python3 CGPA.py
```

Run the automated test suite:

```bash
python3 -m unittest discover -s tests -v
```

## Project Structure

```text
CGPA/
├── CGPA.py          # Main CLI calculator, predictor & persistence
├── tests/
│   └── test_cgpa.py # Unit tests (scales, predictor, filename safety, history)
├── LICENSE          # MIT License
└── README.md        # Project documentation
```
