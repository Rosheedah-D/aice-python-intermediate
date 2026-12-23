
# Import the required modules
import my_utils
from datetime import datetime


def generate_report():
    # Get the current date and time
    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Generate report details using my_utils
    greeting = my_utils.greet("Rosheedah")
    total = my_utils.add_numbers(40, 60)
    average = my_utils.calculate_average([70, 80, 90, 100])

    # Print the report
    print("=" * 40)
    print("       PYTHON MINI REPORT")
    print("=" * 40)
    print("Course:", my_utils.COURSE_NAME)
    print("Date:", current_date)
    print(greeting)
    print("Total:", total)
    print("Average score:", average)
    print("=" * 40)


# Main guard
if __name__ == "__main__":
    generate_report()



