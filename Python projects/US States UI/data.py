import pandas
from turtle import Turtle
class Data:
    def __init__(self) -> None:
        self.data = pandas.read_csv("50_states.csv")
        self.states_list = self.data["state"].to_list()
        self.t = Turtle()
        self.t.penup()
        self.t.hideturtle()

    def get_row(self,input):
        row = self.data[self.data["state"] == f"{input}"]
        x = row.iloc[0]["x"]
        y = row.iloc[0]["y"]
        return x, y

    def state_name_write(self,input):
        self.t.goto(self.get_row(input))
        self.t.write(input, move=False, align='center', font=('Arial', 10, 'bold'))
