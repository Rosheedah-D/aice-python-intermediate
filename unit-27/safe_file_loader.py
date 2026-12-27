def load_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found")
    else:
        line_count = len(content.splitlines())
        print(f"Loaded '{filename}' successfully ({line_count} lines)")
        return content


# Existing file: this script reads itself
load_file(__file__)

# Missing file
load_file("missing_file.txt")

