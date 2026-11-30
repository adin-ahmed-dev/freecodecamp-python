# Employee Class

A small Python project that models an employee with a name, a level and a salary. It uses properties, getters and setters to validate every change, so an employee can never end up with invalid data.

> Practice project built while following the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.

## Features

- Four levels with a minimum salary each: `trainee` ($1000), `junior` ($2000), `mid-level` ($3000), `senior` ($4000)
- `name` must be a string
- `level` must be a valid level, cannot be set to the same level, and cannot go down (promotions only)
- Changing the level resets the salary to the base salary of the new level
- `salary` must be a number and cannot be lower than the minimum of the current level
- Readable `__str__` and developer-friendly `__repr__`

## Requirements

- Python 3.8 or newer
- No external libraries

## How to run

```bash
cd employee-class
python employee.py
```

## Usage

```python
from employee import Employee

charlie_brown = Employee('Charlie Brown', 'trainee')
print(charlie_brown)                      # Charlie Brown: trainee
print(f'Base salary: ${charlie_brown.salary:.2f}')

charlie_brown.level = 'junior'            # promotion
charlie_brown.salary = 2550.5             # raise above the base salary
```

## Example output

```
'name' updated to 'Charlie Brown'.
'Charlie Brown' promoted to 'trainee'.
Salary updated to $1000.00.
Salary updated to $1000.00.
Charlie Brown: trainee
Base salary: $1000.00
'Charlie Brown' promoted to 'junior'.
Salary updated to $2000.00.
Salary updated to $2550.50.
```

## Validation rules

| Action | Result |
|---|---|
| `name = 5` | `TypeError: 'name' must be a string.` |
| `level = 'boss'` | `ValueError: Invalid value 'boss' for 'level' attribute.` |
| `level = 'junior'` (already junior) | `ValueError: 'junior' is already the selected level.` |
| `level = 'trainee'` (from junior) | `ValueError: Cannot change to lower level.` |
| `salary = 'abc'` | `TypeError: 'salary' must be a number.` |
| `salary = 1500` (junior) | `ValueError: Salary must be higher than minimum salary $2000.00.` |

## What I practiced

- Classes, `__str__` and `__repr__`
- Properties with `@property` and setters
- Input validation with `TypeError` and `ValueError`
- Class-level data shared by all instances
- Using `hasattr` to handle the first assignment inside `__init__`

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
