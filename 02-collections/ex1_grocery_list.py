grocery_list = []
option = "1.add \n2.remove \n3.show \n4.quit \n"
response = input(option)

while response != "4" or response != "4":
    print("top of loop, response is", response)
    option = "1.add \n2.remove \n3.show \n4.quit \n"
    if response == "3":
        print(grocery_list)
        new_response = input(option)
        response = new_response
    elif response == "1":
        print("response is 1")
        add_grocery = input("What would you want to add? ")
        grocery_list.append(add_grocery)
        print(add_grocery)
        
        if add_grocery:
            confirm = input("Is that all? yes or no? ")
            if confirm != "yes":
                print("confirm loop")
            else:
                new_response = input(option)
                response = new_response
    elif response == "2":
        print(grocery_list)
        item_remove = input("Which item would you like to remove? \n")
        print(item_remove)  
        if item_remove in grocery_list:
            grocery_list.remove(item_remove)
            print(grocery_list)
            new_response = input(option)
            response = new_response
        else:
            print("This item isn't in your list")
        new_response = input(option)
        response = new_response
    else:
        break
print(grocery_list)