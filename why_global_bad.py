# Плохо: через global
score = 10

def add_points_bad():
    global score
    score = score + 5

add_points_bad()
print(score)  # 15

# Но что, если ты захочешь добавить 5 к score, но НЕ менять оригинал?
# С global это сделать невозможно. Ты всегда меняешь глобальную переменную.

def add_points_good(value):
    result = value + 5
    return result

current_score = 10
new_score = add_points_good(current_score)
print(new_score)  # 15
print(current_score)  # 10 (не изменилось!)