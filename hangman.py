import random

# List of 5 predefined words
words = ["apple", "tiger", "python", "mango", "chair"]

# Select a random word
secret_word = random.choice(words)

# Initialize variables
guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("================================")
print("       HANGMAN GAME")
print("================================")

while wrong_guesses < max_guesses:

    # Display hidden word
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses:", wrong_guesses)
    print("Remaining chances:", max_guesses - wrong_guesses)

    # Check whether the player won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You Won!")
        break

    # Get input from player
    guess = input("\nGuess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet!")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Display final result
if wrong_guesses == max_guesses:
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)

print("\nThanks for playing!")
print(secret_word)