"enter marks and give them grade"
marks = int(input("enter your marks"))
if marks >= 70:
    print("A grade")
elif marks >= 60 and marks <70:
    print("B Grade")
elif marks >= 50 and marks <60:
    print("grade C")
elif marks >=40 and marks<50:
    print("D geade")
else:
    print("fail")