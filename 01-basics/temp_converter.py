# number = 0
print((32 - 32) * 5/9)
# fc = (number - 32) * 5/9
print( 0 * 9/5 + 32)
# cf = number * 9/5 + 32

menu = "Menu: \n 1 = Convert C to F \n 2 = Convert F to C \n Q = Quit"
response = menu

while response != "q" and response != "Q":
    response = input(f"{menu}\n")
    if response == "1":
        number = int(input("Input a Celsius you want to convert to Fahrenheit: " ))
        cf = number * 9/5 + 32
        print(f"{number}°C is {cf}°F")
    if response == "2":
        number = int(input("Input a Fahrenheit you want to convert to Celsius: " ))
        fc = (number - 32) * 5/9
        print(f"{number}°F is {fc}°C")
    if response != "1" and response != "2" and response != "q" and response != "Q":
        print("Invalid Input! Please input one of the following options.")