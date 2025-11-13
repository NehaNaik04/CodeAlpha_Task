import random

# --- Step 1: List of words ---
words = ["apple", "banana", "cherry", "orange", "grapes"]

# --- Step 2: Choose a random word ---
word = random.choice(words)
guessed_letters = []  # to store guessed letters
attempts = 6  # total allowed wrong guesses

print("🎯 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {attempts} incorrect guesses allowed.\n")

# --- Step 3: Main game loop ---
while attempts > 0:
    # display current progress
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word.strip())

    # check if player has guessed all letters
    if all(letter in guessed_letters for letter in word):
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # ask user for input
    guess = input("Enter a letter: ").lower()

    # validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single valid letter.\n")
        continue

    # check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!\n")
        continue

    # add guess to guessed_letters
    guessed_letters.append(guess)

    # check if guess is correct
    if guess in word:
        print("✅ Good guess!\n")
    else:
        attempts -= 1
        print("❌ Wrong guess!")
        print(f"Remaining attempts: {attempts}\n")

# --- Step 4: Game over check ---
if attempts == 0:
    print("💀 Game Over! The word was:", word)
