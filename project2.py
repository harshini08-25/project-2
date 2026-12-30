
import random
import string
from collections import Counter

best_score = 0


# -------------------------------
# NUMBER GUESSING GAME
# -------------------------------

def play_game():
    global best_score

    while True:
        secret_number = random.randint(1, 100)
        max_attempts = 5
        attempts = 0
        wrong_guesses = 0
        won = False

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100.")
        print("You have 5 attempts.")

        while attempts < max_attempts:
            try:
                guess = int(input("Enter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:
                    print("Congratulations! You guessed correctly!")
                    won = True
                    break

                elif guess > secret_number:
                    print("Too high!")

                else:
                    print("Too low!")

                wrong_guesses += 1
                print("Attempts remaining:", max_attempts - attempts)

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        if not won:
            print("\nGame over!")
            print("The correct number was:", secret_number)

        score = max(0, 100 - wrong_guesses * 10)

        print("Your score:", score)

        if score > best_score:
            best_score = score

        print("Your best score:", best_score)

        choice = input("\nPlay again? (yes/no): ")

        if choice.lower() not in ["yes", "y"]:
            break


# -------------------------------
# WORD COUNTER
# -------------------------------

def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return None

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()
    counts = Counter(words)

    return counts


def word_counter():
    print("\n===== WORD COUNTER =====")

    counts = count_words("sample.txt")

    if counts is None:
        return

    if not counts:
        print("No words found in the file.")
        return

    print("Total words:", sum(counts.values()))
    print("Unique words:", len(counts))

    print("\nTop 10 Most Common Words:")
    print("-------------------------")

    for word, frequency in counts.most_common(10):
        print(f"{word:<15}{frequency:>5}")


# -------------------------------
# MAIN MENU
# -------------------------------

def main():
    while True:
        print("\n==============================")
        print("       PYTHON PROJECT")
        print("==============================")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":
            play_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
