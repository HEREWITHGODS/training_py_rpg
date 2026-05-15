# inventory = []
#
# inventory.append("Sword")
# inventory.append("Shield")
# inventory.append("Healing potion")
#
# print(f"Your inventory is {inventory}")
#
# removed = inventory.pop()
# print(f"You used: {removed}")
# print(f"Left: {inventory}")
#
# inventory.remove("Sword")
# print(f" After sword losing: {inventory}")

inv = ["Dungeon key", "Torch", "Gold"]
item = input("What do you want to find? ")

if item in inv:
    print(f"Yes, {item} is in the inventory.")
else:
    print(f"Sorry, {item} is not in the inventory. Keep farm")
