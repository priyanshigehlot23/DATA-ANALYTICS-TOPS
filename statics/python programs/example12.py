"accept three numbers from user biggest number print"
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))
if num1>num2 and num1>num3:
    print(f"number {num1} is biggest")
elif num2>num1 and num2>num3:
   print(f"number {num2} is biggest")
elif num3>num1 and num3>num2:
    print(f"number{num3} is biggest")
else:
    print("out og range")