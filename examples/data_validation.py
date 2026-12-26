def validate_user(name, age, email):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name is required")

    if isinstance(age, bool) or not isinstance(age, int):
        raise TypeError("Age must be an integer")

    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120")

    if not isinstance(email, str) or "@" not in email:
        raise ValueError("Invalid email address")

    return {
        "name": name.strip(),
        "age": age,
        "email": email.strip()
    }
