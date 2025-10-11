import random

secret = random.randint(1, 10)
guess = None

while guess != secret:
    guess = int(input("Guess number (1-10): "))
    if guess < secret:
        print(f"Too low!")
    elif guess > secret:
        print(f"Too high!")
print("You got it!")