# RPG Character

Creates an RPG character with a validated name and stats, shown as dots.

> Built while following the freeCodeCamp Python curriculum (lab).

## What it does

- Name must be a string, not empty, at most 10 characters and without spaces
- Strength, intelligence and charisma must be integers between 1 and 4 that add up to 7
- Returns the name and one line per stat, with full dots (●) and empty dots (○) to reach 10

## How to run

```bash
cd rpg-character
python main.py
```

## Example output

```
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
```

## What I practiced

- Input validation
- `all()`, `any()` and `sum()`
- String multiplication
- `zip()` and `join()`

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
