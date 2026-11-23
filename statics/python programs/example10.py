"""  elif statement : for multiple condition
syntax:
if condition:
   statement
elif condition:
statement
elif condition:
statement
else:
statement
"""
number=int(input("enter number:"))
if number >= 10 and number <=20:
    print("number between 10 to 20")
elif number>=21 and number <=30:
    print("number between 21 to 30")
else:
    print("number out of range")

