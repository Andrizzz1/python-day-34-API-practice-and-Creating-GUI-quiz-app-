from tkinter import *
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"
import os
trueImg = os.path.join("images","true.png")

falseImg = os.path.join("images","false.png")

class QuizInterface:
    def __init__(self, quiz_brain:QuizBrain ):
        self.quiz = quiz_brain
        self.window =Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR,pady=20,padx=20)

        self.Score = Label(text="Score:0",bg=THEME_COLOR,fg="white")
        self.Score.grid(row = 0, column = 1)

        self.canvas = Canvas(width=300,height=250,bg="white")
        self.question_text = self.canvas.create_text(150,125,text="some text",width=280,font=("Arial",15,"italic"))
        self.canvas.grid(row=1,column = 0,columnspan=2, pady=50)

        self.true = PhotoImage(file=trueImg)
        self.false = PhotoImage(file=falseImg)
        self.truebtn = Button(image=self.true, command= self.true_pressed )
        self.truebtn.grid(row=2,column = 0)
        self.falsebtn = Button(image=self.false, command=self.false_pressed )
        self.falsebtn.grid(row=2, column=1)
        self.get_next_question()

        self.window.mainloop() 

    def get_next_question(self):
        if self.quiz.still_has_questions():
            self.Score.config(text= f"score {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text = q_text)
        else:
            self.canvas.itemconfig(self.question_text, text = f"Total Score:{self.quiz.score}")
            self.truebtn.config(state="disabled")
            self.falsebtn.config(state="disabled")
    def true_pressed(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)
    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)
    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config( bg = "green")
            self.window.after(1000, self.reset_and_next)
        else:
            self.canvas.config( bg = "red")
            self.window.after(1000, self.reset_and_next)

    def reset_and_next(self):
        self.canvas.config( bg = "white")
        self.get_next_question()