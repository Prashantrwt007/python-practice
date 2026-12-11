#guess game :in how many tries can u guess the number decided by the computer.
import random
print("welcome to the guessing game")
print("i'm thinking of a number")
secret_number=random.randint(1,10)
guess=0
attempts=0
while guess!=secret_number:
    guess=int(input("enter your guess : "))
    attempts=attempts+1
    if(guess==secret_number):
        print(f"you guessed it correctly in {attempts} tries!")
    elif(guess>secret_number):
        print("your guess is too high,try again!")
    else:
        print(f"your guess is too low,try again!")
