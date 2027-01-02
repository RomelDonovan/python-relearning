import random


number = random.randint(1, 100)
guess_counter = 0
print("I'm thinking of a number between 1 and 100")

while True:
    try:
        guess = int(input("What number am I thinking of?\n"))
        if guess > 100 or guess < 1:
            print("Numbers between 1 and 100 only")
            continue

        guess_counter += 1
        if guess > number:
            print("Lower, try again")
        elif guess < number:
            print("Higher, try again")
        else:
            if guess_counter == 1:
                word = "guess"
            else:
                word = "guesses"
            print(f"Congrats! You got it in {guess_counter} {word}")
            break
    except ValueError:
        print("Please input a whole number")