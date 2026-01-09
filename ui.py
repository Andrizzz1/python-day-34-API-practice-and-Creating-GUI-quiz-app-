from tkinter import *
THEME_COLOR = "#375362"
import os
trueImg = os.path.join("images","true.png")

falseImg = os.path.join("images","false.png")

class QuizInterface:
    def __init__(self, apitext):
        self.window =Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR,pady=20,padx=20)

        self.Score = Label(text="Score:0",bg=THEME_COLOR)
        self.Score.grid(row = 0, column = 1)

        self.canvas = Canvas(width=300,height=250,bg="white")
        self.canvas.create_text(150,125,text=apitext,width=280,font=("Arial",15,"italic"))
        self.canvas.grid(row=1,column = 0,columnspan=2)

        self.true = PhotoImage(file=trueImg)
        self.false = PhotoImage(file=falseImg)
        self.truebtn = Button(image=self.true)
        self.truebtn.grid(row=2,column = 0)
        self.falsebtn = Button(image=self.false)
        self.falsebtn.grid(row=2, column=1)


        self.window.mainloop()