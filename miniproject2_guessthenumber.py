# Mini Project – Guess the Number Game
# Concepts Used: while loop and user input.
# Sample Run:
# Guess a number between 1 and 100: 40
# Too low! Try again: 70
# Too high! Try again: 55
# Congratulations, Saumya! You guessed it right 🎉
import random
def guess_the_number():
    number_to_guess = random.randint(1, 100)
    guessed = False
    print("Guess a number between 1 and 100:")
    
    while not guessed:
        user_input = input()
        try:
            user_guess = int(user_input)
            if user_guess < 1 or user_guess > 100:
                print("Please guess a number within the range of 1 to 100.")
                continue
            if user_guess == number_to_guess:
                print("Congratulations, Saumya! You guessed it right 🎉")
                guessed = True
            else:
                if user_guess < number_to_guess:
                    print("Too low! Try again:")
                else:
                    print("Too high! Try again:")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 100.")
            print("Guess again:")
guess_the_number()