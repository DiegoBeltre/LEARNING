from tkinter import *

root = Tk()

eN = Entry(root, width=50)
eN.grid(row=1, column=2, columnspan=2, pady=20)

def bclick ():
    input_text = eN.get()
    clicklabel = Label(root, text="", fg="green")
    clicklabel.config(text=f"You typed: {input_text}")
    clicklabel.grid( padx=50, pady=70)

myLabel = Label(root, text="TITLE")
myLabel2 = Label(root, text="TEST")
button1 = Button(root, text="POOPOO",  command=bclick, fg="red", bg="Lightgrey", activebackground="darkgrey")
space = Label(root, text="                  ")

myLabel.grid(row=0, column=0)
myLabel2.grid(row=0, column=1)
button1.grid(row=3, column=0)
space.grid(row=2, column=0, columnspan=2)

root.mainloop()



