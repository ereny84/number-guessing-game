import random
import time


def log_recorder(choice, found, count):
    log_file = "log.txt"
    with open(log_file, "a") as file:
        file.write(f"Choice: {choice}, Found?: {found}, Count: {count}\n")
        file.write("-" * 30 + "\n")


play = 1

print("--------------------------------------------------------------------------------------------")
print("Welcome to our game!")
print("In this game, you have to find the mystery number. Some hints will be given to you.")
print("You can guess 7 times.")
print("Numbers start from 0 and goes to 100.")
print("---------------------------------------------------------------------------------------------")

while play == 1:
    numbers = list(range(0, 101))
    choice = random.choice(numbers)

    found = False
    count = 7
    for i in range(7):
        while True:
            try:
                guess = int(input("\nPlease enter your number = "))
                break

            except ValueError:
                print("You have to enter an integer.")

        if guess > choice:
            print("Go down!")

        elif guess == choice:
            print("\nGood job, the number was {}.". format(choice))
            print("You found the correct number in {} attempts." .format(i + 1))
            found = True
            count = i + 1
            break

        else:
            print("Go up!")

    log_recorder(choice, found, count)

    if found == False:
        print("\nSorry, you used your 7 attempts.")
        print("The answer was {}." .format(choice))

    time.sleep(2)
    while True:
        try:
            play = int(input("\nWanna play again? (1 to play, 2 to quit) = "))
            if play == 1 or play == 2:
                break

            else:
                print("You have to type 1 or 2.")

        except ValueError:
            print("You have to type 1 or 2.")


else:
    print("Program is closing...")
    time.sleep(3)
    quit()
