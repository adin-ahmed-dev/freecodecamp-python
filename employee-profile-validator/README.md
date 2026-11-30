# Employee Profile Validator

Cleans and checks employee data (names, emails, phone numbers, codes) using string methods.

> Built while following the freeCodeCamp Python curriculum (workshop).

## What it does

- Finds the `@` position and extracts the username from an email
- Cleans messy names and emails with `strip()`, `title()` and `lower()`
- Removes dashes from a phone number and splits/rejoins an address
- Checks codes and emails with `startswith()`, `endswith()` and `count()`

## How to run

```bash
cd employee-profile-validator
python main.py
```

## Example output

```
Email: alice.johnson@company.com
Position of @: 13
Username: alice.johnson
Has @ symbol: True
Has .com: True
Original name: '  sARaH dAVis  '
Cleaned name: 'Sarah Davis'
Original email: '  SARAH.DAVIS@COMPANY.COM  '
Cleaned email: 'sarah.davis@company.com'
Name badge: SARAH DAVIS
Email: sarah.davis@company.com
Username: sarah.davis
Display name: Sarah Davis
Phone with dashes: 123-456-7890
Phone without dashes: 1234567890
Address parts: ['123 Main Street', 'Springfield', 'IL']
Rejoined: 123 Main Street | Springfield | IL
Code: EMP-2024-SD
Starts with EMP: True
Clean email: sarah.davis@company.com
Ends with .com: True
Dots in email: 2
Dashes in code: 2
```

## What I practiced

- String methods
- Slicing with `find()`
- `split()` and `join()`
- Boolean checks with `in`

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
