# Simple Scientific Calculator

This repository provides a small scientific calculator written in Python. It
includes both a command-line experience and a graphical desktop application for
Windows packaging. The calculator supports arithmetic, trigonometric functions,
logarithms, and a few other handy operations.

## Requirements

* Python 3.8 or newer (no additional dependencies are required)

## Running the command-line calculator

From the root of the repository, launch the interactive calculator with:

```bash
python scientific_calculator.py
```

You will see a numbered list of available operations. Enter the number that
corresponds to the desired operation, provide the prompted operands, and the
calculator will display the result. Enter `q` at any time to exit.

## Launching the graphical calculator

The graphical interface is built with Tkinter (bundled with Python on Windows).
Launch it with:

```bash
python gui_calculator.py
```

The window lets you pick an operation from a dropdown, enter the required
values, and display the result or an error message if the input is invalid.

## Packaging a Windows executable

To distribute the graphical calculator as a standalone Windows application,
install [PyInstaller](https://pyinstaller.org/en/stable/) and build a bundled
executable:

```bash
py -m pip install pyinstaller
py -m PyInstaller --onefile --windowed gui_calculator.py
```

The resulting executable appears in the `dist` directory. You can rename it and
share it with users who do not have Python installed. Include the generated
`gui_calculator.exe` together with any files in the `dist` folder when
distributing.

## Using the calculator programmatically

You can also import and use the `Calculator` class directly in your own Python
code:

```python
from scientific_calculator import Calculator

calc = Calculator()
result = calc.perform("1", 3, 4)  # Addition example
print(result)
```
