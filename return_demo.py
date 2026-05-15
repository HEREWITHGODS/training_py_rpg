# def double(x):
#     result = x * 2
#     return result
#
# value = double(5)
# print(value)
#
# print(double(100))
#
# total = double(3) + double(4)
# print(total)

def check_age(age):
    if age < 18:
        return "Too young"
    return "Welcome"

print(check_age(6))
print(check_age(25))
print(check_age(18))