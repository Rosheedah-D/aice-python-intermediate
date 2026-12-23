import os
from datetime import datetime, timedelta

# current date and time
now = datetime.now()

print("--- Datetime Module ---")
print(f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Readable format: {now.strftime('%A, %d %B %Y, %I:%M %p')}")

# deadline calculation
days_to_deadline = 7
deadline = now + timedelta(days=days_to_deadline)
print(f"Deadline ({days_to_deadline} days from now): {deadline.strftime('%A, %d %B %Y, %I:%M %p')}")

# directory check
folder_name = "practice_output"

print("\n--- OS Module ---")
if os.path.isdir(folder_name):
    print(f"Directory '{folder_name}' already exists.")
else:
    os.makedirs(folder_name)
    print(f"Directory '{folder_name}' did not exist, so it was created.")
