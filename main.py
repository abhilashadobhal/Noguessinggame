'''import random

num = 1
print("Welcome to the no. guesssing game")
print("Guess the no between 1 and 50")
print("You will get 10 chances")
secret_no = random.randint(1,50)

attempts = 10

while num <=10:
    print(f"You have {attempts} attempts left")
    guess =int(input("Enter the no:"))
    if guess == secret_no:
        print("Congrats, your guess is correct")
        break
    else:
        if guess > secret_no:
            higher_lower = "lower"
        else:
            higher_lower = "higher"
        print(f"Your Guess is Wrong! Try {higher_lower} number")


        
    num +=1
    attempts -= 1'''


import random

print("Welcome to the Number Guessing Game 🎯")
print("Guess the number between 1 and 50")
print("You have 10 chances\n")

secret_no = random.randint(1, 50)
attempts = 10

while attempts > 0:
    print(f"Attempts left: {attempts}")

    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number!\n")
        continue

    if guess < 1 or guess > 50:
        print("Number must be between 1 and 50\n")
        continue

    if guess == secret_no:
        print("🎉 Congratulations! Your guess is correct.")
        break
    elif guess > secret_no:
        print("Wrong guess! Try a LOWER number.\n")
    else:
        print("Wrong guess! Try a HIGHER number.\n")

    attempts -= 1

if attempts == 0:
    print(f"😢 Game Over! The correct number was {secret_no}")

    