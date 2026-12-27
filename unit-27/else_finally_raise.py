def convert_to_number(value):
    try:
        number = int(value)
    except ValueError:
        print(f"Error: '{value}' is not a valid number")
    else:
        print(f"Success: converted to {number}")
        return number
    finally:
        print("Conversion attempt complete")


def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age


convert_to_number("25")
convert_to_number("abc")

for test_age in (21, -5):
    try:
        print(f"Age set to {set_age(test_age)}")
    except ValueError as error:
        print(f"Error: {error}")

