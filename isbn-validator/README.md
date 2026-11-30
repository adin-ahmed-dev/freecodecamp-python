# ISBN Validator (Debug)

Validates ISBN-10 and ISBN-13 codes by checking their check digit. The starting code had bugs, which are listed below.

> Built while following the freeCodeCamp Python curriculum (debugging lab).

## What it does

- Reads an ISBN and its length (10 or 13) separated by a comma
- Calculates the expected check digit from the other digits
- Prints `Valid ISBN Code.` or `Invalid ISBN Code.`

## Bugs fixed

1. `len(isbn, length)` was changed to `len(isbn)`
2. The main digits now use `isbn[:length - 1]` so the check digit is not included
3. The check digit is read from `isbn[length - 1]` to avoid an `IndexError`

## How to run

```bash
cd isbn-validator
python main.py
```

## Example output

```
Enter ISBN and length: 0306406152,10
Valid ISBN Code.

Enter ISBN and length: 0306406153,10
Invalid ISBN Code.

Enter ISBN and length: 9780306406157,13
Valid ISBN Code.
```

## What I practiced

- Reading error messages and debugging
- Slicing and indexing (`isbn[:length - 1]`, `isbn[length - 1]`)
- Check digit calculation
- Taking input with `input()`

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
