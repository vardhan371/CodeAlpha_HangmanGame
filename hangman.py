import random

words = ["python", "apple", "mango", "tiger", "train"]

hangman = [
    """
       -----
       |   |
           |
           |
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
      /|   |
           |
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
      / \\  |
           |
    =========
    """
]

score = 0

print("===== WELCOME TO HANGMAN =====")

while True:

    word = random.choice(words)
    guessed = []
    wrong = 0

    while wrong < 6:

        print(hangman[wrong])

        display = ""

        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("Word:", display)
        print("Score:", score)
        print("Wrong attempts:", wrong, "/ 6")

        if all(letter in guessed for letter in word):
            print("Congratulations! You won!")
            score += 10
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet!")
            continue

        if guess in guessed:
            print("You already guessed this letter!")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            wrong += 1

    if wrong == 6:
        print(hangman[wrong])
        print("Game Over!")
        print("Correct word:", word)

    print("Final score:", score)

    again = input("Play again? (yes/no): ").lower()

    if again != "yes":
        print("Thanks for playing!")
        break