'''
carson brown
cop 1000
midterm
10-15-25
'''
# Description: this program simulates a simple lottery draw, allows the user to guess one
#              and gives feedback based on the guess. It covers sll the material taught so far
import random

MIN_NUMBER = 1
MAX_NUMBER = 50
winning_number = random.randint(MIN_NUMBER, MAX_NUMBER)

attempts = 1
guessed = False

while attempts <= 3 and not guessed:
    try:
        guess = int(input(f"Attempt {attempts} - Guess a number between {MIN_NUMBER} and {MAX_NUMBER}: "))
        if MIN_NUMBER <= guess <= MAX_NUMBER:
            print(f"Your guess of {guess} is valid.")
            if guess == winning_number:
                print("Congratulations! You guessed the winning number!")
                guessed = True
            elif guess < winning_number:
                print("Too Low! The winning number is higher.")
            else:
                print("Too High! The winning number is lower.")
        else:
            print(f"Error: Your guess must be between {MIN_NUMBER} and {MAX_NUMBER}.")
    except ValueError:
        print("Error: Invalid input. Please enter a whole number.")
    attempts += 1


    
                          
                        
