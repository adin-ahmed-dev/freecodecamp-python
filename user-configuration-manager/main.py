def add_setting(settings, pair):
    key, value = pair   
    key, value = key.lower(), value.lower()
    if key not in settings:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"
    else:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

def update_setting(settings, pair):
    key, value = pair   
    key, value = key.lower(), value.lower()
    if key not in settings:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    else:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"

def delete_setting(settings, key):  
    key = key.lower()
    if key not in settings:
        return "Setting not found!"
    else:
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"

def view_settings(settings):
    if not settings:
        return "No settings available."
    else:
        result = "Current User Settings:\n"
        for key, value in settings.items():         
            result += f"{key.capitalize()}: {value}\n"
        return result

test_settings = {
    "theme": "dark",
    "language": "english",
    "notifications": "enabled"
}


if __name__ == "__main__":
    settings = dict(test_settings)
    print(add_setting(settings, ('Volume', 'High')))
    print(update_setting(settings, ('Theme', 'Light')))
    print(delete_setting(settings, 'language'))
    print(view_settings(settings))
