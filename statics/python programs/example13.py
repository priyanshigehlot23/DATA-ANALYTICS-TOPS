""" NESTED if: when we want to call multiple
conditons inside the another if statments its called nested if statement
syntax:
if condition:
 statement
 if condition:
  statment
 else:
 statment
else:
 if condition: 
    statment
else:
  statement

 """

db_email="admin@gmail.com"
db_password="123456"
db_username="admin"

u_email=input("enter your email")
u_password=input("enter your password")
if u_email==db_email:
    if u_password==db_password:
        print(f"welcome{db_username}")
    else:
        print("invalid password")
else:
    print("inalid email")