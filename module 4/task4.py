import random

number_to_guess = random.randint(1, 10)
print("I have picked a number between 1 and 10. Try to guess it!")

while True:
    try:
        user_guess = int(input("Enter your guess: "))
        if user_guess < 1 or user_guess > 10:
            print("Please enter a number between 1 and 10.")
            continue

        if user_guess < number_to_guess:
            print("Too low!")
        elif user_guess > number_to_guess:
            print("Too high!")
        else:
            print(f"Correct! The number was {number_to_guess}.")
            break
    except ValueError:
        print("Invalid input! Please enter an integer between 1 and 10.")