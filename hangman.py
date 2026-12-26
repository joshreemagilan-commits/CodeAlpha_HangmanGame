
import random

words = ["python", "apple", "computer", "school", "program"]

word = random.choice(words)
guessed = []
attempts = 6

print("WELCOME TO HANGMAN GAME!")

while attempts > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts)

    if all(letter in guessed for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet!")

    elif guess in guessed:
        print("You already guessed that letter!")

    else:
        guessed.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts -= 1

if attempts == 0:
    print("\nYou lost! The word was:", word)
