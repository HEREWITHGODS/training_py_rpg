import random

name = "qyro" #input("What is your name? "
herb_color = ["green", "red", "blue"]
monster_type = ["goblin", "wolf", "bear", "skeleton"]
store_inv = ["small_heal", "medium_heal", "large_heal"]
inventory = []
health = 100
gold = 0

quest = False
kills = 0

print(f"Welcome to the game, {name}!")
print("Now you are in start location")


def game():
    while True:
        print(f"HP:{health}|Gold:{gold}|Inv:{inventory}")
        print("Where will you go? (forest/village)")
        choice = input("> ")
        if choice == "forest":
            forest()
        if choice == "village":
            village()

def village():
    print("""
You're in a village
What you want to do?
1. Go to the store
2. Find a old man(quest)
3. Find a bed for a night(-5 gold)
""")
    choice = input("> ")
    if choice == "1":
        store()
    if choice == "2":
        old_man()
    if choice == "3":
        sleep()
def forest():
    global health, kills
    print("""
You are in a forest"
You hear a strange sound from bush""")
    while True:
        check_stats()
        print("""What you want to do next?
1. Farm herb
2. Go away to village
3. Fight with strange sound
""")
        choice = input("> ")
        if choice == "1":
            founded_herb = random.choice(herb_color)
            print(f"You found a {founded_herb} herb")
            inventory.append(founded_herb)

        if choice == "2":
            village()

        if choice == "3":
            mob_in_bush = random.choice(monster_type)
            print(f"You kill a {mob_in_bush} and lose 30 hp")
            health -= 30
            kills += 1
            if health <=0:
                game_over()
                return

def old_man():
    global gold
    if quest and kills<5:
        print("""
You're already have a quest!
Kill 5 monsters and return""")
    elif quest and kills>=5:
        print("""
Grat's bro!
You complete my question!
I'll give you 1 mill dollars
GL Next
""")
        gold += 1000000
        win()
    else:
        print(f"""
Hello {name}!
I am old man!
I want to give to you one quest
    """)
def sleep():
    global health, gold
    print("Do you want to some rest(cost:5g). You'll get +50hp")
    choice = input("> ")
    if choice == "Yes":
        if gold <5:
            print("You don't have enough gold")
        else:
            print("You're sleeping")
            gold -= 5
            health +=50
    else:
        return
def store():
    global gold, store_inv, health
    print(f"""
You're in a store
what you want to buy?
Store inventory {store_inv}
""")
    choice = input("> ")
    if choice == "small_heal":
        if gold <5:
            print("You don't have enough gold")
        else:
            health +=25
            gold -=5
            print("You use small heal. +25 HP")
            store_inv.remove("small_heal")
    if choice == "medium_heal":
        if gold <15:
            print("You don't have enough gold")
        else:
            health +=50
            gold -=15
            print("You use medium heal. +50 HP")
            store_inv.remove("medium_heal")
    if choice == "large_heal":
        if gold <35:
            print("You don't have enough gold")
        else:
            health +=100
            gold -=35
            print("You use medium heal. +100 HP")
            store_inv.remove("large_heal")
def game_over():
    print("""
You died.
You want to try again?
(Yes or No) 
""")
    choice = input("> ")
    if choice == "Yes":
        pass
    if choice == "No":
        print("Game Over")
        print("Thank you for playing")
        return
def win():
    print("""
You're winner!!!
    """)
def check_stats():
    print(f"HP:{health}|Gold:{gold}|Inv:{inventory}")


game()
