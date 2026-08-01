"""
TASK 1: Hangman Game
A simple text-based game where the player guesses
letters to figure out a hidden word .
"""

import random

# List of words to choose from
words = ["python", "hangman", "programming", "computer", "developer"]

# Pick a random word
secret_word = random.choice(words)
word_length = len(secret_word)

# Game variables
guessed_letters = []
correct_letters = []
wrong_guesses = 0
max_wrong = 6

print("=" * 50)
print("WELCOME TO HANGMAN GAME!")
print("=" * 50)
print(f"\nThe word has {word_length} letters.")
print(f"You have {max_wrong} wrong guesses allowed.\n")

# Main game loop
while wrong_guesses < max_wrong:
    
    # Display the word with blanks
    display = ""
    for letter in secret_word:
        if letter in correct_letters:
            display += letter + " "
        else:
            display += "_ "
    
    print(f"Word: {display}")
    print(f"Wrong guesses left: {max_wrong - wrong_guesses}")
    print(f"Guessed letters: {guessed_letters}\n")
    
    # Check if player won
    if len(correct_letters) == len(set(secret_word)):
        print("YOU WON!")
        print(f"The word was: {secret_word}")
        break
    
    # Get player guess
    guess = input("Guess a letter: ").lower().strip()
    
    # Check if input is valid
    if len(guess) != 1:
        print("Please enter only ONE letter!\n")
        continue
    
    if not guess.isalpha():
        print("Please enter a letter, not a number!\n")
        continue
    
    if guess in guessed_letters:
        print("You already guessed that letter!\n")
        continue
    
    # Add guess to list
    guessed_letters.append(guess)
    
    # Check if guess is correct
    if guess in secret_word:
        correct_letters.append(guess)
        print(f"Good! '{guess}' is in the word!\n")
    else:
        wrong_guesses += 1
        print(f"Wrong! '{guess}' is not in the word.\n")

# Game over message
if wrong_guesses == max_wrong:
    print("GAME OVER!")
    print(f"The word was: {secret_word}")
    print("Try again next time!")
