def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: cannot divide by zero"


def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        return f"Error: '{value}' is not a valid integer"


def safe_list_access(items, index):
    try:
        return items[index]
    except IndexError:
        return f"Error: index {index} is out of range"


print(safe_divide(10, 2))
print(safe_divide(10, 0))

print(safe_convert("42"))
print(safe_convert("abc"))

print(safe_list_access([1, 2, 3], 1))
print(safe_list_access([1, 2, 3], 5))

