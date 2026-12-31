numbers = [3, 8, 12, 5, 20, 7, 15, 10]
threshold = 9

squares = [number ** 2 for number in numbers]
above_threshold = [number for number in numbers if number > threshold]

print("Squares:", squares)
print(f"Values above {threshold}:", above_threshold)

