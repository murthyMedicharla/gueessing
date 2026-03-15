import random

# Computer selects a random number
num = random.randint(1, 100)

print("Computer selected a number from 1 to 100 (inclusive). Now it's your turn!")

turns = 0

while True:
    guess = int(input("Enter your guessed number: "))
    turns += 1

    if guess > num:
        print("Bigger number please")
        break
    elif guess < num:
        print("Lesser number please")
    else:
        print("congratulations ! you guessed correctly.")