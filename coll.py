import random
print("Welcome to game of numbers")
answer =random.randint(1,5)
print("Intstruction guess the number to win")
while True:
    try:
        guess =int(input("Enter your number"))
        if guess <answer :
            print("That is too low try again")
        elif guess >answer :
            print("That is too high try again")
        else:
            print("Congratulations,You beat the game")
            break
    except ValueError:
        print("Only numbers")


