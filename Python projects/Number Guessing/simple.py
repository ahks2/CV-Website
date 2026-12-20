from random import randint

pc_guess = randint(1,100)

user_guess= int(input("Make a guess: "))

def check_answer(user_guess,pc_guess): 
    if user_guess>pc_guess :
        print("too high")
    elif user_guess<pc_guess :
        print("too low")
    else: 
        print("you are correct!")

check_answer(user_guess,pc_guess)
