import random

number = random.randint(1,100)
attempts = 0

print("Welcome to guess the Number Game!")
print("Guess a number between 1 and 100")

while True:
    guess = int(input("Enter your guess:"))
    attempts += 1

    if guess == number:
       print("Correct!You Won!")
       print("Total attempts:",attempts)
       break

    elif guess < number:
        print("Too low!Try Again")

    else:
        print("Too High! Try again")