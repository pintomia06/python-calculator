# Calculator

A simple graphical calculator built with Python and Tkinter. It features a minimal interface with a custom color palette and basic arithmetic operations.

## Preview

![Error](images/syntax-error.png)

![Calculator](images/calculator.png)

## Features

- **Basic arithmetic operations:** Addition, subtraction, multiplication, and division.
- **Interactive interface:** Clickable buttons for entering numbers and operators.
- **Clear button:** Reset the display and start a new calculation.
- **Error handling:** Displays an error message when an invalid expression is entered.
- **Custom interface:** A simple layout with a dark red and pink color palette.

## Requirements

- Python 3.10+
- Tkinter (included with most standard Python installations)

No external Python libraries are required.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/pintomia06/python-calculator.git
   ```

2. Navigate to the project folder:

   ```bash
   cd python-calculator
   ```

3. Run the application:

   ```bash
   python calculator.py
   ```

## How to Use

1. Launch the calculator.
2. Click the number buttons to enter a value.
3. Select an arithmetic operator.
4. Enter the next value.
5. Press `=` to calculate the result.
6. Press `C` to clear the display and start over.

## Supported Operations

| Operator | Operation |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |

## Project Structure

```text
python-calculator/
├── calculator.py
├── README.md
├── .gitignore
└── images/
    └── calculator.png
    └── syntax-error.png
```

## Customization

The calculator's appearance can be modified by adjusting:

- Window dimensions
- Background and display colors
- Button colors
- Font family and size
- Button layout

## Future Improvements

- Add keyboard input support.
- Implement backspace functionality.
- Improve expression validation and error handling.
- Add support for parentheses.
- Improve the display formatting.

## Technologies

- Python
- Tkinter
