print("PASSWORD SECURITY CHECKER")

password = input("PASSWORD: ")
passcheck = len(password)

special = "!@#$%^&*()"
digits = sum(char.isdigit() for char in password)
specialchar = sum(char in special for char in password)

if passcheck <= 8:
    print("TERRIBLE")
elif passcheck > 8:
    print("AMAZING")
if digits < 2:
    print("MORE NUMBERS")
if specialchar < 2:
    print("MORE SPECIAL CHARACTERS")


