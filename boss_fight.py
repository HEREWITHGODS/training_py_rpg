from random import randint

while True:
    cas_number = randint(1, 10)
    guess_count = 0
    print("You'll play casino")

    while guess_count < 5:
        guess_number = input(f"You have {5 - guess_count} guesses. Guess a number between 1 and 10: ")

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
    else:
        print(f"You loose. Secret number was a {cas_number}")
        try_again = input("Do you want to try again? (y/n): ")
        if try_again != "y":
            break
        else:
            continue

    break