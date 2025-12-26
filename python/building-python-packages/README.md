# Building Python Packages Guide

A minimal, working reference template showing how to structure, configure, install, and test a Python package.

![Python](https://img.shields.io/badge/Python-Packaging-3776AB?style=flat-square&logo=python&logoColor=fff)
![Pytest](https://img.shields.io/badge/Pytest-Unit_Tests-0A9EDC?style=flat-square&logo=pytest&logoColor=fff)

---

## Overview

Demonstrates a clean Python package layout including `setup.py`, `MANIFEST.in`, `pytest.ini`, separated runtime vs. development requirements, an example package module (`Package/math.py`), a usage script, and unit tests.

## Key Contents

| Path | Description |
| :--- | :--- |
| `setup.py` | Package configuration and metadata |
| `MANIFEST.in` | Extra files to include in source distributions |
| `pytest.ini` | Pytest configuration |
| `requirements.txt` | Runtime dependencies (`numpy`, `pandas`, `scikit-learn`, `requests`, `python-dotenv`) |
| `requirements-dev.txt` | Development/testing dependencies |
| `Package/__init__.py` / `Package/math.py` | Sample package code |
| `examples/basic_usage.py` | Example script importing the package |
| `tests/test_math.py` | Unit tests for `Package/math.py` |
| `LICENSE` | License file |

## How to Run

```bash
# Install in editable mode with dev dependencies
pip install -r requirements.txt -r requirements-dev.txt
pip install -e .

# Run example and tests
python examples/basic_usage.py
pytest
```

---

[← Back to AI & Data Science Learning Notes](../../README.md)
