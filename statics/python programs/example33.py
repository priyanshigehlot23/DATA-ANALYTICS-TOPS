"TUPlE: collection data type which is represented by ()"
"it is immutable data type we can't change its value after creation"
"syntax:t=()"
t1=(22,44,55,66)
print(max(t1))
print(min(t1))
print(sum(t1))
l1=list(t1)
l1[0]=1001
t=tuple(l1)
print(t)#using type casting we change it to list to 
#change value and again convert##it to tuple
