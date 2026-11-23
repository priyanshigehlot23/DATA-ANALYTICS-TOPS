status=True
while status:
    number=int(input("enter number"))
    choice=input("do you want to continue? press y for yes and press n for no")
    if choice=='n' or choice=='no':
        status=False
    elif choice=='y' or choice=='yes':
        status=True
    else:
        status=False
        print("invalid choice")
