import os

FILENAME = "records.txt"

# Write the initial records
with open(FILENAME, "w") as file:
    file.write("Amara Diallo\n")
    file.write("Kofi Mensah\n")
    file.write("Ngozi Adeyemi\n")

# Append more records without overwriting
with open(FILENAME, "a") as file:
    file.write("Zainab Musa\n")
    file.write("Aisha Kamara\n")

# Check that the file exists before reading it
if os.path.exists(FILENAME):
    with open(FILENAME, "r") as file:
        for number, line in enumerate(file, 1):
            print(f"{number}. {line.strip()}")
else:
    print(f"File not found: {FILENAME}")

