def forest(health, kills):
    new_health = health - 30
    new_kills = kills + 1
    return new_health, new_kills

health, kills = 100, 0
print(health, kills)

health, kills = forest(health, kills)

print(health, kills)