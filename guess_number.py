import random

secret_number = random.randint(1, 10)
attempts = 0

print("===== GUESS THE NUMBER GAME =====")
print("I have selected a number between 1 and 10.")
print("Can you guess it?")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == secret_number:
        print("Congratulations! You guessed the correct number!")
        print("Total attempts:", attempts)
        break

    elif guess < secret_number:
        print("Too low! Try a higher number.")

    else:
        print("Too high! Try a lower number.")