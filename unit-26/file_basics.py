# Write five lines to a file
with open("courses.txt", "w") as file:
    file.write("Python Programming\n")
    file.write("Pharmacology\n")
    file.write("Pharmaceutical Chemistry\n")
    file.write("Pharmaceutics\n")
    file.write("Pharmacognosy\n")

# Reopen the file and read all the lines into a list
with open("courses.txt", "r") as file:
    lines = file.readlines()

# Print each line with a number before it
for number, line in enumerate(lines, 1):
    print(f"{number}. {line.strip()}")


