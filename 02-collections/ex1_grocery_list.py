grocery_list = []
option = "1.add \n2.remove \n3.show \n4.quit \n"
response = input(option)

while response != "4":
    if response == "3":
        print(grocery_list)
        response = input(option)
    elif response == "1":
        add_grocery = input("What would you want to add? ")
        if add_grocery:
            grocery_list.append(add_grocery)
            confirm = input("Is that all? yes or no? ")
            if confirm == "yes":
                response = input(option)
    elif response == "2":
        print(grocery_list)
        item_remove = input("Which item would you like to remove? \n")
        if item_remove in grocery_list:
            grocery_list.remove(item_remove)
            print(grocery_list)
        else:
            print("This item isn't in your list")
        response = input(option)
    else:
        print("Please input a valid number")
        response = input(option)