import random

def ludo_probability():
    dice_numbers = [1, 2, 3, 4, 5, 6]

    while True:
        try:
            user = input("Please choose a number from 1 - 6(enter 'done' to stop the game):- ")

            if user.strip().capitalize() == "Done":
                break

            user = int(user)

            if user not in dice_numbers:
                print("\ninvalid number please enter number from 1-6\n")
                continue

            result = random.choice(dice_numbers)
            print(f"The dice rolled: {result}")

            pro = 1/len(dice_numbers)
            print(f"The probability of getting any number in a dice is:- {pro}\n")

            if result == user:
                print(f"Success! Your number {user} was rolled.\n")
            else:
                print("better luck next time.\n")
                
        except ValueError:
            print("\ninvalid number please enter number from 1-6\n")

res = ludo_probability()
print(res)