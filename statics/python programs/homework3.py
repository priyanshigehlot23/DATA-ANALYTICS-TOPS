"""find sum of odd numbers between 1 and 100 whose square are
greater than 1000"""

"""Find sum of odd numbers between 1 and 100
whose squares are greater than 1000"""

total = 0

for i in range(1, 101):

    sq = i * i

    if i % 2 != 0:
        if sq > 1000:
            total += i

print("Sum of odd numbers:", total)


    
