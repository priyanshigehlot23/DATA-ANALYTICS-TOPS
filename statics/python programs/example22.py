
"""Count positive, negative and zero numbers"""

pos = 0
neg = 0
Zero = 0

for i in range(-20, 21):

    if i > 0:
        pos += 1

    elif i < 0:
        neg += 1

    else:
        Zero += 1

print("Positive numbers:", pos)
print("Negative numbers:", neg)
print("Zero numbers:", Zero)


