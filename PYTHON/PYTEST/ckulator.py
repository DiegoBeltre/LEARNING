from tkinter import *

root = Tk()
root.config()
root.geometry()

def BUTTONENTRY(button_text):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, current + button_text)

def MATHS():
    try:
        Math = eval(entry.get())
        entry.delete(0, END)
        entry.insert(0, str(Math))
    except:
        entry.delete(0, END)
        entry.insert(0,"ERROR")

entry = Entry(root, borderwidth=10, font=("Arial", 30), width=30,)
root.bind('<Return>', lambda Event: MATHS())

Button0 = Button(command=lambda: BUTTONENTRY("0"), text="0", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button1 = Button(command=lambda: BUTTONENTRY("1"), text="1", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button2 = Button(command=lambda: BUTTONENTRY("2"), text="2", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button3 = Button(command=lambda: BUTTONENTRY("3"), text="3", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button4 = Button(command=lambda: BUTTONENTRY("4"), text="4", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button5 = Button(command=lambda: BUTTONENTRY("5"), text="5", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button6 = Button(command=lambda: BUTTONENTRY("6"), text="6", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button7 = Button(command=lambda: BUTTONENTRY("7"), text="7", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button8 = Button(command=lambda: BUTTONENTRY("8"), text="8", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Button9 = Button(command=lambda: BUTTONENTRY("9"), text="9", pady=40, padx=80, bg="lightgrey", font=("Arial", 30))
Buttondec= Button(command=lambda: BUTTONENTRY("."), text=".", pady=7, padx=7, bg="lightgrey", font=("Arial", 30))
Buttonad = Button(command=lambda: BUTTONENTRY("+"), text="+", pady=7, font=("Arial", 30))
Buttonmul = Button(command=lambda: BUTTONENTRY("*"), text="*", pady=7, font=("Arial", 30))
Buttondiv = Button(command=lambda: BUTTONENTRY("/"), text="/", pady=7, font=("Arial", 30))
Buttonsub = Button(command=lambda: BUTTONENTRY("-"), text="-", pady=7, font=("Arial", 30))
Buttoneq = Button(command=lambda: MATHS(), text="=", pady=7, padx=7, font=("Arial", 30))

entry.grid(row=0, column=1)
entry.focus()
Button0.grid(row=4, column=1)
Button1.grid(row=1, column=0)
Button2.grid(row=2, column=0)
Button3.grid(row=3, column=0)
Button4.grid(row=1, column=1)
Button5.grid(row=2, column=1)
Button6.grid(row=3, column=1)
Button7.grid(row=1, column=2)
Button8.grid(row=2, column=2)
Button9.grid(row=3, column=2)
Buttonad.grid(row=5, column=0)
Buttondiv.grid(row=5, column=1)
Buttonmul.grid(row=5, column=2)
Buttonsub.grid(row=6, column=1)
Buttondec.grid(row=6, column=2)
Buttoneq.grid(row=6, column=0)



root.mainloop()