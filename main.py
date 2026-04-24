import random

# Word list
words = ["python", "network", "security", "hacker", "programming", "linux"]

# Choose a random word
word = random.choice(words)
guessed_letters = []
tries = 6


def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def display_hangman(tries):
    stages = [
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
               |
               |
               |
               |
        =========
        """
    ]
    return stages[6 - tries]


# Game loop
print("🎮 Welcome to Hangman!")

while tries > 0:
    print(display_hangman(tries))
    print("\nWord:", display_word(word, guessed_letters))

    guess = input("Guess a letter: ").lower()

    # Validation
    if not guess.isalpha() or len(guess) != 1:
        print("Enter a single valid letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        tries -= 1
        print("Wrong guess!")
    else:
        print("Good guess!")

    # Win check
    if all(letter in guessed_letters for letter in word):
        print("\n🎉 You win! The word was:", word)
        break

# Lose condition
if tries == 0:
    print(display_hangman(tries))
    print("\n💀 You lost! The word was:", word)