scores = [85, 42, 67, 30, 90, 50, 48]

results = ["Pass" if score >= 50 else "Fail" for score in scores]

nested_scores = [[85, 42, 67], [30, 90], [50, 48]]

flat_scores = [score for group in nested_scores for score in group]

print("Scores:", scores)
print("Results:", results)
print("Nested list:", nested_scores)
print("Flattened list:", flat_scores)


