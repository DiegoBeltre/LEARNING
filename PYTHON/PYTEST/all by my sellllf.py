from tkinter import *
import math

root = Tk()

def Click():
    input_text = ewidget.get()
    clabel.config(text=f"{input_text}")

ewidget = Entry(root, borderwidth=7)
Label1 = Label(root, text="PenIslandCalculator", fg="yellow")
BLabel = Button(root, text="ENTER", command=Click, fg="green")
clabel = Label(root)

Label1.grid(row=0, column=0)
BLabel.grid(row=2, column=0)
ewidget.grid(row=1, column=0)
clabel.grid(row=3, column=0)

root.config(bg="black")

root.mainloop()