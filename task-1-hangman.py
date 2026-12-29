
import random

words = ["apple", "python", "tiger", "mango", "school"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6
print("Welcome to Hangman!")

while incorrect_guesses < max_attempts:

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Incorrect guesses left:", max_attempts - incorrect_guesses)

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        incorrect_guesses += 1

else:
    print("\nGame Over!")
    print("The correct word was:", word)