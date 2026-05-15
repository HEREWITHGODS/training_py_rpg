shop_items = ["Sword", "Shield", "Potion", "Bow"]
player_gold = 100
player_inv = []

while True:
    print(f"You have {player_gold} gold.")
    print("What is for sale:", shop_items)
    print("Your inventory: ", player_inv)

    choice = input("What you want to buy (or exit)")

    if choice == "exit":
        break

    if choice in shop_items:
        price = 25
        if player_gold >= price:
            player_inv.append(choice)
            player_gold -= price
            shop_items.remove(choice)
            print(f"You bought {choice}.")
        else:
            print("Sorry, you can't buy.")
    else:
        print("Sorry, that's not a valid choice.")
print("Final inventory: ", player_inv)