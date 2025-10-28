# Simple Scientific Calculator

This repository provides a small command-line scientific calculator written in
Python. It supports arithmetic, trigonometric functions, logarithms, and a few
other handy operations.

## Requirements

* Python 3.8 or newer (no additional dependencies are required)

## Running the calculator

From the root of the repository, launch the interactive calculator with:

```bash
python scientific_calculator.py
```

You will see a numbered list of available operations. Enter the number that
corresponds to the desired operation, provide the prompted operands, and the
calculator will display the result. Enter `q` at any time to exit.

## Using the calculator programmatically

You can also import and use the `Calculator` class directly in your own Python
code:

```python
from scientific_calculator import Calculator

calc = Calculator()
result = calc.perform("1", 3, 4)  # Addition example
print(result)
```
