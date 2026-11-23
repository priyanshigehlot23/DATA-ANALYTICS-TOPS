"""JUMPING STATEMENT
3 TYPES ARE...........
.BREAK=BREAK THE LOOP
SYNTAX:BREAK


.CONTINUE:SKIP THE STATEMENT
SYNTAX:CONTINUE

.PASS:NOTHING TO DISPLAY
SYNTAX:PASS
............................................................................."""


for i in range(1,6):
    num=int(input("enter a number:"))
    if num<0:
        break
    print(f"{num}is valid number")