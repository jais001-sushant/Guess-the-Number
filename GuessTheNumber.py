import random as math

randomnumber = math.randint(1, 100)
print("\nRandom Number is Selected...")

guessnumber = int(input("Guess the Number between 0-100 [type -1 to STOP] : "))

while guessnumber != -1 :
    if guessnumber < 0 :
        print("Enter Valid Input!!\n")
    elif guessnumber == randomnumber :
        print("YOU GUESSED THE CORRECT NUMBER !!\n")
        break
    elif guessnumber < randomnumber :
        print("You guessed smaller number!\n")
    elif guessnumber > randomnumber :
        print("You guessed greater number!\n")

    guessnumber = int(input("Try Again : "))

else : print("Quitting Game !!\n")

