# Creating a Python Package Guide

## 1. Package Structure
Create this folder structure for your package:
```
my_package/
├── setup.py              # Package configuration and metadata
├── requirements.txt      # Package dependencies
├── MANIFEST.in          # Specifies extra files to include in distribution
├── pytest.ini           # Configuration for pytest test framework
├── my_package/          # Main package code
│   ├── __init__.py      # Makes the folder a Python package
│   └── module.py        # Your actual code
├── tests/               # Test files
│   └── test_module.py   # Tests for your code
└── examples/            # Example usage of your package
    └── basic_usage.py   # Basic example scripts
```

## 2. Key Files Explained

### setup.py
The configuration file that tells Python how to install your package.
```python
from setuptools import setup, find_packages

setup(
    name="my_package",
    version="0.1.0",
    author="Your Name",
    description="Package description",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[
        line.strip()
        for line in open('requirements.txt')
        if line.strip() and not line.startswith('#')
    ],
)
```

### requirements.txt
List your package dependencies here:
```
requests>=2.25.1
pandas>=1.2.0
```

### my_package/__init__.py
Makes your code folder a Python package. Can be empty or expose key functions:
```python
from .module import important_function

# What users can import directly from your package
__all__ = ['important_function']
```

### my_package/module.py
Your actual code goes here:
```python
def important_function():
    return "Hello from my package!"
```

### tests/test_module.py
Tests for your code:
```python
from my_package.module import important_function

def test_important_function():
    assert important_function() == "Hello from my package!"
```

### MANIFEST.in
Specifies additional files to include in your package distribution:
```
include README.md
include LICENSE
include requirements.txt
recursive-include tests *.py
recursive-include examples *.py
recursive-include docs *.rst *.py
```

### pytest.ini
Configuration for pytest testing framework:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*

# Test configuration
addopts = 
    -v
    --cov=my_package
    --cov-report=term
    --cov-report=html
    --doctest-modules

# Markers
markers =
    slow: marks tests as slow
    integration: marks tests as integration tests
```

## 3. Building the Package

```bash
# Install build tools
pip install build

# Build package (creates both wheel and source distribution)
python -m build
```

This creates two files in the `dist` folder:
- `my_package-0.1.0.tar.gz`: Source distribution
- `my_package-0.1.0-py3-none-any.whl`: Wheel distribution (pre-built package)

## 4. Using Your Package

### Install in Another Project
```bash
# From local directory
pip install path/to/my_package

# From wheel file
pip install path/to/my_package-0.1.0-py3-none-any.whl

# For development (editable mode)
pip install -e path/to/my_package
```

### Use in Code
```python
# Import and use your package
from my_package.module import important_function
result = important_function()
```

## Tips
- Use clear, descriptive names for your package and modules
- Include docstrings and comments in your code
- Keep your package focused on a specific functionality
- Test your code before building
- Use semantic versioning (X.Y.Z) for version numbers
- Consider adding a README.md and LICENSE file
