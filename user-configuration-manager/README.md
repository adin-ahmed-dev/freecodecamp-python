# User Configuration Manager

Adds, updates, deletes and views user settings stored in a dictionary.

> Built while following the freeCodeCamp Python curriculum (lab).

## What it does

- `add_setting()` adds a new setting, or says it already exists
- `update_setting()` changes an existing setting, or says it does not exist
- `delete_setting()` removes a setting, or says it was not found
- `view_settings()` lists all settings, or says none are available
- Keys and values are stored in lowercase

## How to run

```bash
cd user-configuration-manager
python main.py
```

## Example output

```
Setting 'volume' added with value 'high' successfully!
Setting 'theme' updated to 'light' successfully!
Setting 'language' deleted successfully!
Current User Settings:
Theme: light
Notifications: enabled
Volume: high
```

## What I practiced

- Dictionaries
- Functions that change data passed to them
- String methods like `lower()` and `capitalize()`
- Tuple unpacking

## Credits

Based on the [freeCodeCamp](https://www.freecodecamp.org/) Python curriculum.
