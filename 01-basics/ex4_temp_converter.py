menu = "Menu: \n 1 = Convert C to F \n 2 = Convert F to C \n Q = Quit"

while True:
    response = input(f"{menu}\n")
    if response == "q" or response == "Q":
        break
    elif response == "1":
        while True:
            try:
                number = float(input("Input Celsius to convert to Fahrenheit: "))
                cf = number * 9/5 + 32
                print(f"{number}°C is {round(cf, 1)}°F")
                break
            except ValueError:
                print("Please input a number")
    elif response == "2":
        while True:
            try:
                number = float(input("Input Fahrenheit to convert to Celsius: "))
                fc = (number - 32) * 5/9
                print(f"{number}°F is {round(fc, 1)}°C")
                break
            except ValueError:
                print("Please input a number")
    else:
        print("Invalid Input! Please input one of the following options.")