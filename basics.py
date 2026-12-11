#guess game :in how many tries can u guess the number decided by the computer.
import random
print("welcome to the guessing game")
print("i'm thinking of a number")
print("you got 5 try to guess!")
secret_number=random.randint(1,10)
guess=0
attempts=0
while attempts<5:
    guess=int(input("enter your guess : "))
    attempts=attempts+1
    if(guess==secret_number):
        print(f"you guessed it correctly in {attempts} tries!")
        break
    elif(guess>secret_number):
        print("your guess is too high,try again!")
    else:
        print("your guess is too low,try again!")
    print(f"you have {5-attempts} chances left")

if guess!=secret_number:
        print(f"you lost!the secrete number was {secret_number}")