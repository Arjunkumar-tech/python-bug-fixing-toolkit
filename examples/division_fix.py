def safe_divide(a, b):
    if not isinstance(a, (int, float)):
        raise TypeError("First value must be numeric")

    if not isinstance(b, (int, float)):
        raise TypeError("Second value must be numeric")

    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


if __name__ == "__main__":
    print("Result:", safe_divide(100, 5))
