"""Find the sum of numbers from 1 to 100 using while loop
sum=0
i=1
while i<=100:
    

    sum+=i
    i+=1
    print("sum",{sum})
    ...........................................................................

Print the multiplication table of a number
    
num = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1
..............................................................................
print num 1 to 20 stop at 12

for i in range(1,20):
    if i==12:
        break
    print(i)
...............................................................................
Keep asking for a number until the user enters 0
while True:
    num = int(input("Enter a number: "))

    if num == 0:
        break

    print("You entered:", num)

print("Loop stopped")
...................................................................."""


