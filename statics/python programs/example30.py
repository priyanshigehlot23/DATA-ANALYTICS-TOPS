"""slicing:
[start:stop:step]
s1="PROHRAMMING"
print(s1[0:4])
print(s1[3:7])
print(s1[-3:-5:-1])
print(s1[::-1])#start0 end tl jayga -1 to reverse GNIMMARHORP"""

#check string is palindrome or not
s1="rarar"
rev=s1[::-1]
if s1==rev:
    print("palindrome")
else:
    print("not a palindrome")