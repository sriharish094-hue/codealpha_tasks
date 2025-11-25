import random

# simple hangman game using python
# predefined list of 5 words
words = ["python", "hangman", "developer", "programming", "computer"]

# randomly select one word from the list
secret_word = random.choice(words)

# to store guessed letters
guessed = []

# total number of wrong attempts allowed
attempts = 6

print("Welcome to Hangman Game!")
print("Try to guess the word letter by letter.")
print("_ " * len(secret_word))

while attempts > 0:
    guess = input("\nEnter a letter: ").lower()

    # check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter only.")
        continue

    # if letter already guessed
    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    # check if the letter is present in the word
    if guess in secret_word:
        print("Good one!")
    else:
        attempts -= 1
        print("Wrong guess. Attempts left:", attempts)

    # show current progress
    display = ""
    for ch in secret_word:
        if ch in guessed:
            display += ch + " "
        else:
            display += "_ "
    print("Word:", display.strip())

    # check if the word is completely guessed
    if "_" not in display:
        print("\nYou won! The word is:", secret_word)
        break

if attempts == 0:
    print("\nOut of attempts! The word was:", secret_word)
