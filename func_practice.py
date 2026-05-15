my_inv = ["Sword", "Shield", "Bow", "Axe", "Healing Potion"]
item = "Shovel"
def add_to_inventory(inventory, item):
    inventory.append(item)

def remove_from_inventory(inventory, item):
    if item not in inventory:
        return False
    else:
        inventory.remove(item)
        return inventory, True

def buy_item(gold, cost, item, inventory, hp):
    if item == "Heal":
        hp += 25
        new_gold = gold - cost
        return  new_gold, hp, inventory
    else:
        new_gold = gold - cost
        inventory.append(item)
    return new_gold, hp, inventory

add_to_inventory(my_inv, item)
print(my_inv)

item = "Bow"
new_inv, success = remove_from_inventory(my_inv, item)
print(new_inv)
print(success)

gold = 100
cost = 15
item = "Heal"
HP = 50
new_gold, new_health, new_inventory = buy_item(gold, cost, item, new_inv, HP)
print(new_gold)
print(new_health)
print(new_inventory)

item = "Pickaxe"
new_gold, new_health, new_inventory = buy_item(gold, cost, item, new_inv, HP)
print(new_gold)
print(new_health)
print(new_inventory)