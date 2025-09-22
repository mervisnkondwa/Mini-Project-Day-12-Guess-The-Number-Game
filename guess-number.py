import random

# Generate random number between 1 and 50
secret_number = random.randint(1, 50)

# Track number of attempts
attempts = 0

print("🎯 Welcome to Guess the Number Game!")
print("I have chosen a number between 1 and 50. Can you guess it?")

# Loop until the user guesses correctly
while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
            break
    except ValueError:
        print("Please enter a valid number!")
