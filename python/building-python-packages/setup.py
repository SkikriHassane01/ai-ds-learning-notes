from setuptools import setup, find_packages

# Read the README for the long description
try:
    with open("README.md", "r", encoding="utf-8") as fh:
        long_description = fh.read()
except FileNotFoundError:
    long_description = "MyLib - A collection of Python packages"

setup(
    name="MyLib",
    version="0.1.0",
    author="s=Skikri Hassane",
    author_email="skikri.email@example.com",
    description="A collection of Python packages with various functionalities",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/skikri/MyLib",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.7",
    install_requires=[
        line.strip()
        for line in open('requirements.txt')
        if line.strip() and not line.startswith('#')
    ],
    extras_require={
        'dev': [
            line.strip()
            for line in open('requirements-dev.txt')
            if line.strip() and not line.startswith('#')
        ],
    },
    project_urls={
        "Bug Tracker": "https://github.com/skikri/MyLib/issues",
        "Documentation": "https://mylib.readthedocs.io/",
        "Source Code": "https://github.com/skikri/MyLib",
    },
)
