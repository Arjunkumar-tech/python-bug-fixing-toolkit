# Python Bug Fixing Toolkit

[![Python Tests](https://github.com/Arjunkumar-tech/python-bug-fixing-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/Arjunkumar-tech/python-bug-fixing-toolkit/actions/workflows/tests.yml)

![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
![Tests](https://img.shields.io/badge/tests-6%20passed-success)

A practical Python debugging and error-handling portfolio project.

## Features

- Safe mathematical operations
- Input and data validation
- File handling with exception handling
- Reusable Python functions
- Automated testing using pytest
- GitHub Actions CI

## Project Structure

```text
python-bug-fixing-toolkit/
├── examples/
│   ├── __init__.py
│   ├── division_fix.py
│   ├── data_validation.py
│   └── file_handling.py
├── tests/
│   └── test_examples.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/Arjunkumar-tech/python-bug-fixing-toolkit.git
cd python-bug-fixing-toolkit
pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest tests/ -v
```

Current test suite: 6 tests passed locally.

GitHub Actions CI: Successful.

## Example

```python
from examples.division_fix import safe_divide

result = safe_divide(100, 5)
print(result)
```

Expected output:

```text
20.0
```

## Skills Demonstrated

- Python debugging
- Exception handling
- Input validation
- File handling
- Unit testing
- Continuous Integration

## Scope

This is a portfolio demonstration of common Python debugging patterns. It is not an automatic repair engine for arbitrary Python projects.

## Author

Arjun Kumar

GitHub:
https://github.com/Arjunkumar-tech

