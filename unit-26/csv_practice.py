import csv

FILENAME = "students.csv"
FIELDNAMES = ["name", "country", "course", "score"]

students = [
    {"name": "Amara Diallo", "country": "Senegal", "course": "Python", "score": 88},
    {"name": "Kofi Mensah", "country": "Ghana", "course": "Data Science", "score": 75},
    {"name": "Ngozi Adeyemi", "country": "Nigeria", "course": "Web Development", "score": 92},
    {"name": "Zainab Musa", "country": "Nigeria", "course": "Python", "score": 81},
]

# Write the records to the CSV file
with open(FILENAME, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
    writer.writeheader()
    writer.writerows(students)

# Read the records back and print each one
with open(FILENAME, "r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['name']:<15} | {row['country']:<8} | {row['course']:<16} | {row['score']:>3}")

