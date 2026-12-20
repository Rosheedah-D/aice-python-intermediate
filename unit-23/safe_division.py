
# Demonstrating Guard Clauses and Safe Division

def safe_divide(a, b):
    # Guard clause: check if the denominator is zero.
    if b == 0:
        return None, "Error: Division by zero is not allowed."

    # Perform division if the denominator is not zero.
    result = a / b
    return result, None


# Valid division case
result, error = safe_divide(10, 2)

if error:
    print("Valid case:", error)
else:
    print("Valid case: 10 / 2 =", result)


# Invalid division case
result, error = safe_divide(10, 0)

if error:
    print("Invalid case:", error)
else:
    print("Invalid case: 10 / 0 =", result)

