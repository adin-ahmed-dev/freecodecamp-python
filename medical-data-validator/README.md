# Medical Data Validator

Checks a list of patient records and reports which fields are invalid.

> Built while following freeCodeCamp's Python workshop: [Medical Data Validator](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator).

## What it does

- Checks that the data is a list or tuple and every item is a dictionary
- Checks that each record has exactly the keys `patient_id`, `age`, `gender`, `diagnosis`, `medications`, `last_visit_id`
- Validates each field: ID format (`p` + digits), age 18 or older, gender, diagnosis, medications list, visit ID format (`v` + digits)
- Prints which fields are wrong and at which position, or `Valid format.` if everything is fine

## How to run

```bash
cd medical-data-validator
python main.py
```

## Example output

```
Valid format.
```

## What I practiced

- Lists and dictionaries
- Regular expressions with `re.fullmatch`
- Type checking with `isinstance`
- Comparing sets to find missing or extra keys

## Note

All patient data in this project is fake sample data. Never upload real patient information to a public repository.

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
