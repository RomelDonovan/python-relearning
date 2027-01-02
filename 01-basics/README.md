# Basics

Covers: variables, input/output, if/else, loops

## Exercises

- [x] **`ex1_greeter.py`** - Ask for the user's name and age. Print a greeting and the year they'll turn 100.
- [x] **`ex2_number_guess.py`** - Pick a random number 1-100 (`import random`). Let the user guess, saying 'higher' or 'lower', until they get it. Count the guesses.
- [x] **`ex3_fizzbuzz.py`** - Print 1 to 100. Multiples of 3 print 'Fizz', of 5 print 'Buzz', of both print 'FizzBuzz'.
- [x] **`ex4_temp_converter.py`** - Menu: convert C→F or F→C. Keep running until the user types 'q'.

## How to run

From the main `python-relearning` folder:

```
cd 01-basics
python ex1_greeter.py
```

## What I learned

- ex1_greeter - I used datetime so i dont need to manually input a new year each time
- ex2_number_guess - random is a module i import and randint is similar to range but gives me random outputs
- ex3_fizzbuzz - The modulus operator gives me the remainder after dividing a number with another
- ex4_temp_converter - Break only stops the second loop so the first loop keeps running and shows the menu again