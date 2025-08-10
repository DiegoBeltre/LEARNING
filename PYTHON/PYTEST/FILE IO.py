from tkinter import *
from cryptography.fernet import Fernet
import base64
import hashlib
import os

with open("GIGA FOLDER", "r") as R:
    TEXT = R.read()
    print(TEXT)
print("Y or N")
CLEARPROMPT = input("CLEAR?: ")

def CLEAR ():
        if CLEARPROMPT.upper() == "Y":
            with open("GIGA FOLDER", "w") as S:
                S.write("")
CLEAR()

with open("GIGA FOLDER", "a") as A:
    A.write(input("\n>") + "\n")

with open("GIGA FOLDER", "r") as R:
    TEXT = R.read()
    print(TEXT)








