import math
import random

# math operations
number = 49
decimal = 7.3
radius = 5

print("--- Math Module ---")
print(f"Square root of {number}: {math.sqrt(number)}")
print(f"Ceiling of {decimal}: {math.ceil(decimal)}")
print(f"Floor of {decimal}: {math.floor(decimal)}")
print(f"Value of pi: {math.pi}")
print(f"Area of a circle with radius {radius}: {math.pi * radius ** 2:.2f}")

# random operations
fruits = ["apple", "banana", "mango", "orange", "pineapple"]

print("\n--- Random Module ---")
print(f"Random integer from 1 to 100: {random.randint(1, 100)}")
print(f"Random fruit: {random.choice(fruits)}")

random.shuffle(fruits)
print(f"Shuffled fruits: {fruits}")

print(f"Three random fruits without repeats: {random.sample(fruits, 3)}")

