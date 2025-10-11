def grade():
    score = float(input("Enter the score (0-100): "))
    while score < 0 or score > 100:
        print("Score out of scope.")
        score = float(input("Enter the score (0-100): "))
    if score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")

grade()