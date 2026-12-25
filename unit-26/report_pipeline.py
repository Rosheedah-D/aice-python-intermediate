import os

SOURCE_FILE = "courses.txt"
REPORT_FILE = "course_report.txt"

if not os.path.exists(SOURCE_FILE):
    print(f"File not found: {SOURCE_FILE}")
else:
    # Step 1: Read
    with open(SOURCE_FILE, "r") as file:
        raw_lines = file.readlines()

    # Step 2: Process (remove blank lines and number the courses)
    processed = []
    for line in raw_lines:
        course = line.strip()
        if course:
            processed.append(f"{len(processed) + 1:02d}. {course}")

    # Step 3: Write
    with open(REPORT_FILE, "w") as file:
        file.write("COURSE REPORT\n")
        file.write("=" * 30 + "\n")
        for entry in processed:
            file.write(entry + "\n")
        file.write("=" * 30 + "\n")
        file.write(f"Total courses: {len(processed)}\n")

    print(f"Report written: {len(processed)} courses processed.")

