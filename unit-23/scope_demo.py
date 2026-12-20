
# Demonstrating Python Variable Scope

# Global variable: accessible throughout the program.
counter = 0


def demonstrate_local_variable():
    # Local variable: created and accessed inside this function.
    name = "Rosheedah"
    print("Local variable:", name)


def demonstrate_global_variable():
    # Accessing a global variable without modifying it.
    print("Global variable:", counter)


def increase_counter():
    # The global keyword allows us to modify the global counter.
    global counter
    counter += 1
    print("Updated counter:", counter)


# Calling the functions to demonstrate variable scope.
demonstrate_local_variable()
demonstrate_global_variable()

# Calling the function several times to increase the counter.
increase_counter()
increase_counter()
increase_counter()

