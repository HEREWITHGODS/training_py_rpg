# # level = 10
# hero_class = input("Choose your class: warrior, mage, archer")
has_key =True
skill_level = 8

# # if level >=5:
# #     print("You're strong enough to enter the dungeon")
# # else:
# #     print("Go to level up, weak")
#
# if hero_class == "warrior":
#     print("+50 to strength")
# elif hero_class == "mage":
#     print("+30 to mana")
# elif hero_class == "archer":
#     print("+20 to dexterity")
# else:
#     print("You choose wrong class. Villager as Default")

if has_key and skill_level>=5:
    print("Door is open. Come in")
else:
    print("Door is closed.")