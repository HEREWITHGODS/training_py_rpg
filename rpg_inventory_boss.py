player_gold = 50
player_inventory = []

while True:
    print("What you want to do?")
    print("1. Check inventory")
    print("2. Add item")
    print("3. Delete item")
    print("4. Exit")

    choice = input("> ")
    if choice == "1":
        print(f"Your inventory is {player_inventory}")
    if choice == "2":
        if player_gold >= 10:
            player_inventory.append(input("What item do you want to add? "))
            player_gold -= 10
        else:
            print("You don't have enough money!")
    if choice == "3":
        choice = input("What item do you want to delete? ")
        if choice in player_inventory:
            player_inventory.remove(choice)
    if choice == "4":
        print(f"Your inventory is {player_inventory} and you have {player_gold} gold!")
        break