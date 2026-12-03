
import random
import re

def number_guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                score = max(100 - (attempts - 1) * 10, 10)
                print("Congratulations! You won!")
                print("Attempts:", attempts)
                print("Score:", score)
                break

        except ValueError:
            print("Enter a valid number.")


def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = input("Enter filename: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

        if not words:
            print("The file is empty.")
            return

        frequency = {}

        for word in words:
            frequency[word] = frequency.get(word, 0) + 1

        sorted_words = sorted(
            frequency.items(),
            key=lambda item: item[1],
            reverse=True
        )

        print("Total words:", len(words))
        print("Word Frequency:")

        for word, count in sorted_words[:10]:
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found.")


while True:
    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")
