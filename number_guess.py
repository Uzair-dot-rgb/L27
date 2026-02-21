#Import the necessary modules
import random
import time

#Pick a random number from 1 to 100
number = random.randint(1, 100)

def intro():
    print("May I ask your name?")
    global name 
    name = input()
    print(name + ", I am thinking of a number between 1 and 100.")
    if (number%2 == 0):
        x = 'even'
    else:
        x = 'odd'
    print("Try to guess the number. It is an "+ x +" number.")
    time.sleep(.5)
    print("You have 6 chnaces to guess.")
    
def pick():
    guess_taken = 0
    #If number of guesses is less than 6
    while guess_taken < 6:
        time.sleep(.5)
        enter = input("Guess: ")
        try:
            guess = int(enter)
            #If the guess is in the range
            if guess >= 1 and guess <= 100:
                guess_taken += 1
                if guess_taken < 6:
                    if guess < number:
                        print("Your guess is too low.")
                    if guess > number:
                        print("Your guess is too high.")
                    if guess != number:
                        print("Try again.")
                    #IF your guess is right then we are going to jump out of the while loop
                    if guess == number:
                        break
            if guess > 100 or guess < 1:
                print("That number is not within the range. Please enter a number between 1 and 100.")
        except:
            print("I don't think "+ enter +" is a number. Please enter a number")
    if guess ==  number:
        print("Good job "+ name +"! You have guessed the number in "+ str(guess_taken) +" guesses!")
    if guess != number:
        print("The number I was thinking of was " + str(number) + ".")
playagain = "yes"
while playagain == "yes":
    intro()
    pick()
    print("Do you want to play again? Yes or No?")
    playagain = input().lower()
                

