import random

number_guess = random.randint(1, 100)

while True:
    try:
        user = int(input("Guess a number between 1 and 100: "))
        if user < number_guess:
            print("Go High!")
        elif user > number_guess:
            print("Go Low")
        else:
            print("You guessed it right!")
            break
    except ValueError:
        print("Please enter a valid number.")