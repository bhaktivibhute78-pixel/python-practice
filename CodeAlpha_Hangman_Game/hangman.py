import random

WORDS = ["python", "variable", "function", "iterator", "package"]
MAX_WRONG = 6

def show_progress(secret, guessed):
    return " ".join(letter if letter in guessed else "_" for letter in secret)

def play_hangman():
    secret = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("Welcome to Hangman!")
    print("Guess the word:", show_progress(secret, guessed))

    while wrong < MAX_WRONG:
        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue
        if guess in guessed:
            print("You already tried that letter.")
            continue

        guessed.add(guess)

        if guess in secret:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong! Attempts left:", MAX_WRONG - wrong)

        print(show_progress(secret, guessed))

        if "_" not in show_progress(secret, guessed):
            print("You won! The word was:", secret)
            return

    print("Game over! The word was:", secret)

play_hangman()
