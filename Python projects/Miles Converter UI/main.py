from tkinter import *

def miles_to_km ():
    miles = int(input_miles.get())
    km = miles*1.6
    text_Miles.config(text=km)

screen = Tk()
screen.title("Converter")
# screen.minsize(width=300,height=100)

input_miles = Entry()
input_miles.grid(row=1,column=2)

text_miles = Message(text="Miles")
text_miles.grid(row=1,column=3)

text_is_equal_to = Message(text="is equal to",width=100)
text_is_equal_to.grid(row=2,column=1)

text_Miles = Message()
text_Miles.grid(row=2,column=2)

text_Km = Message(text="Km")
text_Km.grid(row=2,column=3)

caculate_button = Button(text="Caculate",command=miles_to_km)
caculate_button.grid(row=3,column=2)
# canvas = Canvas(height=100,width=400)
# canvas.grid()






screen.mainloop()
