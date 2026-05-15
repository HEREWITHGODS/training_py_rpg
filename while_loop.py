from random import randint
# counter = 1
#
# while counter <=5:
#     print(f"Bot made step number: {counter}")
#     counter += 1
# print("Cycle was finished. Bot is tired")

# while True:
#     command = input("Enter 'exit' to escape: ")
#     if command == "exit":
#         print("You're escaped!")
#         break
#     print(f"You write: {command}, i'll go next")

cas_number = randint(1, 10)
guess_count = 0
print("You'll play casino")
while True:
    guess_number = input("Guess a number between 1 and 10: ")

    if not guess_number.isdigit():
        print("Please enter a number")
        continue

    guess_number = int(guess_number)
    guess_count += 1

    if guess_number < cas_number:
        print("Your guess was too low")
    elif guess_number > cas_number:
        print("Your guess was too high")
    else:
        print(f"Congratulations, correct number is {cas_number} and you win, you guessed {guess_count} times.")
        print("You gained 100exp")
        break