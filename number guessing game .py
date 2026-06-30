import random

print("===================================")
print(" Welcome to Number Guessing Game ")
print("===================================")

secret_number = random.randint(1, 100)

attempts = 0

while True:

    guess = int(input("Guess a number between 1 and 100: "))

    attempts += 1

    if guess < secret_number:
        print("Too Low! Try Again.\n")

    elif guess > secret_number:
        print("Too High! Try Again.\n")

    else:
        print("\n🎉 Congratulations!")
        print("You guessed the correct number.")
        print("Total Attempts:", attempts)
        break