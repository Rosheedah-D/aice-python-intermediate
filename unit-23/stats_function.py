
# Demonstrating Multiple Return Values in Python

def analyse(numbers):
    # Calculate the minimum, maximum, and average.
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)

    # Return three values.
    return minimum, maximum, average


# Create a list of numbers.
scores = [45, 78, 90, 65, 82, 55]

# Call the function and unpack the returned values.
lowest, highest, average_score = analyse(scores)

# Print each result clearly.
print("Numbers:", scores)
print("Minimum:", lowest)
print("Maximum:", highest)
print("Average:", average_score)

