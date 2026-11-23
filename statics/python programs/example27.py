"""string:collection of characters string which
represent by single quotes or double
eg:
name='oiyu' """

s1="python"
print(s1)
print(len(s1))#lenght
print(s1.upper())
print(s1.lower())
print(s1.capitalize())
print(s1.title())
print(s1.split())
#wihtout using len find lenght
s2="hello"
count=0
for i in s2:
    count+=1
    print("length",count)