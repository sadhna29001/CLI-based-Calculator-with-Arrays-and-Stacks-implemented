# CLI Calculator with Arrays and Stacks

A command-line calculator implementation that demonstrates the use of **Stack** data structures and **Array** operations for expression evaluation.

## Features

✨ **Two Notation Modes:**
- **Infix Notation**: Standard mathematical notation (e.g., `5 + 3 * 2`)
- **RPN (Reverse Polish Notation)**: Postfix notation (e.g., `5 3 2 * +`)

📊 **Advanced Operations:**
- Basic arithmetic: `+`, `-`, `*`, `/`
- Integer division: `//`
- Modulo: `%`
- Exponentiation: `**`
- Parentheses support in infix mode

📝 **Additional Features:**
- Calculation history tracking
- Error handling for invalid expressions
- Interactive menu-driven interface

## Project Structure

```
CLICalculator/
├── stack.py           # Stack implementation using arrays
├── calculator.py      # Calculator with RPN and infix evaluation
├── main.py            # CLI interface
└── README.md          # Documentation
```

## Installation

No external dependencies required! Uses only Python 3 standard library.

```bash
cd CLICalculator
python3 main.py
```

## Usage

### Running the Calculator

```bash
python3 main.py
```

### Infix Mode (Standard Math Notation)

```
Enter expression: 5 + 3 * 2
Result: 11
```

Remember to use spaces between tokens!

### RPN Mode (Postfix Notation)

```
Enter expression: 5 3 2 * +
Result: 11
```

In RPN:
- `5 3 +` = 5 + 3 = 8
- `5 3 2 * +` = 5 + (3 * 2) = 11
- `10 2 / 3 4 * +` = (10 / 2) + (3 * 4) = 17

## Stack Implementation

The `Stack` class uses a Python list as the underlying array structure:

```python
class Stack:
    def __init__(self):
        self.items = []  # Array-based storage
    
    def push(item):      # Add to top
    def pop():           # Remove from top
    def peek():          # View top without removing
    def is_empty():      # Check if empty
    def size():          # Get number of items
```

## Calculator Algorithm

### RPN Evaluation (Stack-Based)
1. Scan tokens from left to right
2. If token is a number, push to stack
3. If token is operator, pop two operands, apply operation, push result
4. Final stack contains the result

### Infix to RPN Conversion (Shunting Yard Algorithm)
Converts standard mathematical notation to RPN:
- Uses an operator stack to manage precedence
- Handles parentheses correctly
- Respects operator associativity (especially for `**`)

## Examples

### Example 1: Basic Arithmetic
```
Infix: 10 + 5 * 2
RPN:   10 5 2 * +
Result: 20
```

### Example 2: Exponentiation
```
Infix: 2 ** 3 + 1
RPN:   2 3 ** 1 +
Result: 9
```

### Example 3: With Parentheses
```
Infix: ( 10 + 5 ) * 2
RPN:   10 5 + 2 *
Result: 30
```

## Error Handling

The calculator validates:
- Invalid tokens (non-numeric values)
- Insufficient operands for operators
- Too many operands in expression
- Mismatched parentheses
- Division by zero

## Learning Objectives

This project demonstrates:

1. **Stack Data Structure**: Implementation and usage
2. **Array Operations**: Dynamic array manipulation
3. **Algorithm**: Shunting Yard algorithm for expression parsing
4. **Operator Precedence**: Correct evaluation order
5. **CLI Design**: User-friendly command-line interface

## Future Enhancements

Possible improvements:
- Support for variables and constants
- Function support (sin, cos, sqrt, etc.)
- Decimal precision control
- Expression saving and loading
- Graph plotting for functions
- User-defined variables

---

**Author**: CLI Calculator Project  
**Language**: Python 3  
**License**: MIT
