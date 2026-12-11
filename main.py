
import random
import string
from collections import Counter


# Number Guessing Game
def number_guessing_game(best_score):
    print("\n===== NUMBER GUESSING GAME =====")

    
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    print("I have selected a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        guess_input = input("\nEnter your guess: ")

        if not guess_input.isdigit():
            print("Invalid input! Please enter a whole number.")
            continue

        guess = int(guess_input)

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess == secret_number:
            score = 100 - ((attempts - 1) * 10)
            print("\nCongratulations! You guessed the correct number.")
            print("Attempts used:", attempts)
            print("Your score:", score)

            best_score = max(best_score, score)
            break

        elif guess < secret_number:
            print("Too Low! Try a higher number.")

        else:
            print("Too High! Try a lower number.")

        print("Attempts remaining:", max_attempts - attempts)

    else:
        print("\nGame Over!")
        print("The correct number was:", secret_number)
        print("Your score: 0")

    print("Best score this round:", best_score)
    return best_score


# Word Counter Tool
def count_words(path="sample.txt"):
    print("\n===== WORD COUNTER =====")

    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return

    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()

    counts = Counter(words)

    print("\nTotal words:", sum(counts.values()))
    print("Unique words:", len(counts))

    print("\nTop 10 Most Common Words:")
    print("-" * 25)

    for word, count in counts.most_common(10):
        print(f"{word:<15}{count:>5}")


# Main Menu

def main():
    best_score = 0

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":
            best_score = number_guessing_game(best_score)

        elif choice == "2":
            count_words()

        elif choice == "3":
            print("\nThank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
