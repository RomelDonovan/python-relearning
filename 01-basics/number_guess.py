import random
number = random.randint(1, 100)
print(number)
print("I'm thinking of a number between 1 to 100")
guess = int(input("What number am I thinking of? "))

while guess != number:
    if guess > number:
        guess = int(input("lower, try again "))
        print(number)
    if guess < number:
        guess = int(input("higher, try again "))
        print(number)
    if guess == number:
        print(f" Congrats the number I was thinking of was {number}")
else:
    print("Good game!")