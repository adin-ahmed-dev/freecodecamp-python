# Caesar Cipher

Encrypts and decrypts text by shifting letters, keeping case and ignoring other characters.

> Built while following the freeCodeCamp Python curriculum (workshop).

## What it does

- `encrypt(text, shift)` shifts each letter forward, `decrypt(text, shift)` shifts back
- Shift must be an integer between 1 and 25
- Uppercase and lowercase letters are kept, spaces and symbols stay the same
- Built with `str.maketrans()` and `translate()`

## How to run

```bash
cd caesar-cipher
python main.py
```

## Example output

```
iuhhFrghFdps
```

## What I practiced

- String slicing
- `str.maketrans()` and `translate()`
- Default parameters
- Validating input, including excluding `bool`

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
