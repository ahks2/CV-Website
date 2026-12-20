from turtle import Turtle,Screen
from data import Data
data = Data()
screen = Screen()
screen.bgpic("blank_states_img.gif")


states_nummber = 50
while states_nummber != 0:
    user_input = screen.textinput("States Game!", f"Remaining: {states_nummber}\nGuess the state:").title()
    # if user_input == "Exit" :
    #     break
    if user_input == None :
        break
    elif user_input in data.states_list :
        states_nummber -= 1
        data.state_name_write(user_input)
    else:
        pass

screen.mainloop()
