# Advanced Python Examples

A practical collection of Python examples covering advanced language features, object-oriented programming, typing, concurrency, decorators, templates, and common developer utilities.

## Overview

This repository is designed as a hands-on reference for exploring Python beyond the fundamentals. Each topic is organized into a focused module or notebook and contains runnable examples for experimentation and learning.

## Topics

| Area | Topics covered |
| --- | --- |
| **Core Python** | Pattern matching, built-in identifiers, runtime type checks |
| **Object-Oriented Programming** | Special methods, properties, variable scope, dataclasses, NumPy subclassing |
| **Decorators** | Closures, function and class decorators, stacked and parameterized decorators |
| **Typing** | Protocols and runtime-checkable protocols |
| **Context Managers** | Working-directory management and file handling |
| **Containers** | Enumerations and named tuples |
| **Function Tools** | Partial functions and callable utilities |
| **Concurrency** | Event objects and basic concurrency examples |
| **Logging** | Severity levels, ordered log output, numbering, and file logging |
| **Templates** | Jinja template generation, variables, loops, and includes |
| **Additional Utilities** | Regular expressions, circular imports, and third-party library examples |

## Repository Structure

```text
advPython/
|-- src/
|   |-- basic/
|   |-- circularImports/
|   |-- concurrency/
|   |-- containers/
|   |-- contextmanager/
|   |-- decorators/
|   |-- functionTools/
|   |-- jinjaTemplates/
|   |-- logger/
|   |-- objectOriented/
|   |-- regex/
|   |-- testLibs/
|   `-- typeHint/
`-- README.md
```

The object-oriented examples include Jupyter notebooks for dataclasses and variable scope, alongside standalone Python scripts.

## Requirements

- Python 3.10 or newer
- Optional packages:
  - `numpy` for NumPy subclass examples
  - `jinja2` for Jinja template examples
  - `absl-py` for the Abseil example

It is recommended to use a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install optional dependencies as needed:

```powershell
python -m pip install numpy jinja2 absl-py
```

## Running the Examples

Clone the repository and enter the project directory:

```powershell
git clone https://github.com/mansooralodhi/advPython.git
cd advPython
```

Run a standalone example from the repository root:

```powershell
python src\basic\matchCase.py
python src\containers\enumClass.py
python src\decorators\iii_functionDecorator.py
python src\functionTools\partialFunctions.py
```

For modules that use relative paths, change into their example directory first. For example:

```powershell
cd src\jinjaTemplates
python 1.basicGenerator.py
```

Open the notebook examples with Jupyter:

```powershell
jupyter notebook src\objectOriented
```

## Example Areas

### Object-Oriented Python

- Special methods such as `__new__` and `__slots__`
- Property setters, getters, and deleters
- Class and instance variable behavior
- Dataclass fields, `__post_init__`, `asdict`, and keyword-only fields
- NumPy array subclassing and custom attributes

### Functional and Declarative Patterns

- First-class functions and closures
- Function, class, stacked, nested, and parameterized decorators
- Context managers implemented with classes and `contextlib`
- Partial functions
- Runtime-checkable protocols

### Utilities

- Custom enum and named-tuple containers
- Severity-based logging and log file output
- Regular-expression unit conversion
- Jinja template rendering

## Contributing

Contributions that add clear, focused examples are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Keep examples small and well explained.
4. Test the example with the relevant Python version.
5. Open a pull request.

When adding a new topic, place it in an appropriate folder under `src/` and update this README when necessary.
