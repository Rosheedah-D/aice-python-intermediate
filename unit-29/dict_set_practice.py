names = ["Ada", "Tunde", "Fatima", "Chidi", "Zainab", "Femi", "Amina"]
scores = [85, 42, 67, 30, 90, 50, 74]

score_map = {name: score for name, score in zip(names, scores)}

first_letters = {name[0] for name in names}

print("Name to score:", score_map)
print("Unique first letters:", first_letters)


