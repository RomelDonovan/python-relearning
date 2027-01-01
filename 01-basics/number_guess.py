import random


number = random.randint(1, 100)
guess_counter = 0
print(number)
print("I'm thinking of a number between 1 to 100")
guess = int(input("What number am I thinking of? "))
guess_counter += 1

if guess == number:
    print(f" Congrats! you got the number that I was thinking of in {guess_counter} guess")

else:
    while guess != number:
        if guess > number:
            print(guess_counter)
            guess = int(input("lower, try again "))
            guess_counter += 1
            # print(number)
            # print(guess_counter)
        if guess < number:
            print(guess_counter)
            guess = int(input("higher, try again "))
            guess_counter += 1
            # print(number)
            # print(guess_counter)
        if guess == number:
            print(f" Congrats! you got the number that I was thinking of in {guess_counter} guesses")
    else:
        print("Good game!")