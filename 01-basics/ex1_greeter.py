from datetime import date


today = date.today()
name = input("What is your name?\n")
while True:
    try:
        age = int(input("What is your age?\n"))
        if age >= 100:
            print(f"{age}...sure you are, dinosaur. Try again")
        elif age <= 0:
            print(f"{age}! How is this possible.. Try again")
        else:
            year = 100 - age + today.year
            print(f"Hello {name}, in {year} you'll be 100 years old")
            break
    except ValueError:
        print("Please enter a whole number")