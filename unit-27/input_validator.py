def get_valid_age(minimum=1, maximum=120):
    while True:
        try:
            age = int(input(f"Enter your age ({minimum}-{maximum}): "))
            if age < minimum or age > maximum:
                raise ValueError(f"Age must be between {minimum} and {maximum}")
        except ValueError as error:
            print(f"Invalid input: {error}. Please try again.")
        else:
            return age


age = get_valid_age()
print(f"Valid age entered: {age}")

