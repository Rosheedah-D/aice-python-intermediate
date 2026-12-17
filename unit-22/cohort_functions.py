
def get_grade(score):
    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 45:
        return "D"
    if score >= 40:
        return "E"
    return "F"


def get_remark(grade):
    if grade == "A":
        return "Excellent"
    if grade == "B":
        return "Very Good"
    if grade == "C":
        return "Good"
    if grade == "D":
        return "Pass"
    if grade == "E":
        return "Fair"
    return "Fail"


def print_result(student):
    grade = get_grade(student["score"])
    remark = get_remark(grade)

    print(f"Student: {student['name']}")
    print(f"Score: {student['score']}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print("-" * 30)


# Cohort data
students = [
    {"name": "Aisha", "score": 85},
    {"name": "Fatimah", "score": 72},
    {"name": "Maryam", "score": 58},
    {"name": "Khadijah", "score": 38}
]

# Process each student
for student in students:
    print_result(student)

