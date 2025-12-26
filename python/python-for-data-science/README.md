# Python for Data Science

Hands-on module-by-module Python curriculum organized into **11 topic folders** spanning basics, OOP, SQLite databases, logging, and concurrency.

![Python](https://img.shields.io/badge/Python-11_Modules-3776AB?style=flat-square&logo=python&logoColor=fff)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks_&_Scripts-F37626?style=flat-square&logo=jupyter&logoColor=fff)

---

## Overview

Each numbered directory targets a specific Python capability needed for data science and backend workflows, using short, focused Jupyter notebooks and standalone `.py` scripts.

## Key Contents

| Folder | Contents |
| :--- | :--- |
| `01. Basics python/` | `SyntaxSemantics`, `variables`, `DataTypes`, `operators` notebooks |
| `02. ControlFlow/` | `ConditionalStatement`, `loops` notebooks |
| `03. DataStructer/` | `list`, `tuples`, `sets`, `Dictionaries` notebooks |
| `04. Functions/` | `functions.ipynb` |
| `05. modules/` | `01. importModules.ipynb`, `requirements.txt` (`numpy`, `matplotlib`) |
| `06. FileOperations/` | `fileoperations.ipynb` |
| `07. Exceptions/` | `exceptions.ipynb` |
| `08. Class&Objects/` | OOP notebooks (classes, access modifiers, inheritance, polymorphism, encapsulation, abstraction, magic methods) |
| `09. workingWithDataBases/` | `sqlite.ipynb` and sample `example.db` |
| `10. Logging/` | `logging.ipynb` |
| `11.multiprocessing_and_multithreading/` | 6 Python scripts covering threading, multiprocessing, and `ProcessPoolExecutor` / `ThreadPoolExecutor` examples |

## How to Run

```bash
# Notebooks (modules 01–10)
pip install jupyter numpy matplotlib
jupyter notebook

# Concurrency scripts (module 11)
python "11.multiprocessing_and_multithreading/Multi_threading02.py"
```

---

[← Back to AI & Data Science Learning Notes](../../README.md)
