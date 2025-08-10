print("DICK SIZE ESTIMATOR (DSE)")
foot = float(input("Shoe Size: "))
finger = float(input("Finger Length: "))
length = foot / finger
print(length ,  "inches")

if length <= 4:
    print("Hella small homie")
elif length >= 5 or length < 7:
    print("Good lookin meat mane")
elif length >= 7:
    print("GIMME A TASTE")
print("ESTIMATE COMPLETE")