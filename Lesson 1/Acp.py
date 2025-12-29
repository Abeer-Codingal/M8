import random

# List of numbers given to Harsh
numbers = [10, 20, 30, 40, 50, 60, 70]

# Judge randomly chooses a number from the list
chosen_number = random.choice(numbers)

# Harsh guesses the number
guess = int(input("Guess a number from the list {}: ".format(numbers)))

# Checking the guess
if guess > chosen_number:
    print("Your guess is higher than the original number.")
elif guess < chosen_number:
    print("Your guess is smaller than the original number.")
else:
    print("Congratulations! You guessed the correct number.")
