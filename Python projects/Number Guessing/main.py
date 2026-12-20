import random

def input_check(name,op1) :
    name = input(f"Choose a {name}. {op1}: ").lower()
    while name not in op1:
        name = input(f"Wrong input. {name} is incorrect, try again: ")
    return name


numbers = []
for n in range (101):
    numbers.append(n)
pc_guess = random.choice(numbers)


print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 0 and 100.")

# difficulty = ""
difficulty = input_check("difficulty",["easy","hard"])



if difficulty == "easy":
    attemps = 10
elif difficulty == "hard" :
    attemps = 5

print(f"You have {attemps} attemps remaining to guess the number.")

user_guess = int(input("Make a guess: "))

def guess():
    user_guess = int(input("Make a guess: ")) 
    while user_guess>100 or user_guess<0 : 
        user_guess = int(input("Wrong input. Make a guess: "))
    return user_guess

while attemps!= 0 :
    dif = abs(user_guess-pc_guess)
    if dif == 0:
            print("Correct!")
            attemps= 0
    elif dif < 6 : 
            attemps-=1
            print(f"Very Close!, {attemps} attemps remaining.")
            user_guess= guess() 
    elif 5< dif < 16 :
            attemps-=1
            print(f"Close!, {attemps} attemps remaining.")
            user_guess= guess()     
    elif 15< dif < 26 :
            attemps-=1
            print(f"far!, {attemps} attemps remaining.")
            user_guess= guess() 
    elif 25< dif :
            attemps-=1
            print(f"too far!, {attemps} attemps remaining.")
            user_guess= guess()
