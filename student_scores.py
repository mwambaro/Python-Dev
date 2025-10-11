students = ["Alice", "Bob", "Clara"]
scores = [85, 92, 78]
scores_file = {word: scores[i] for i, word in enumerate(students)}
print("Student scores: {}".format(scores_file))
scores_bonus = {word: scores[i]+5 for i, word in enumerate(students)}
print("With bonus (+5): {}".format(scores_bonus))
best_students = {name: score for name, score in scores_bonus.items() if score >= 90}
print("Best students (90+): {}".format(best_students))