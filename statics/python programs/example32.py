"""LIST:contain disimilar elements represented by[] index start from 0
l1=["hello",23,true,44.6]
print(l1)
there are 3 ways to add new element in existing list
a. append(): when we want to add new element at the end of the list
list.append(new element)


b. extend(): when we want to store multiple elements in single list
l1.extend([122,344,555])

c. insert():when we want to insert new elements at specific index position

d remove():when we want to remove specific element from list

e pop(): when we want to remove last elemnt
f clear(): to remove all elements fom the list
g del():to delete list from family

h index():to get tge index value of element
"""
l1=["python","java","php","flutter"]
print(l1)
print(l1[0])
for item in l1:
    print(item)
l1.append("world")
print(l1)
l1.extend([10001,10002])
print(l1)
l1.insert(2,"aiml")
print(l1)
l1.remove("java")
print(l1)
l1.pop()
print(l1)
indexvalue=l1.index("php")
print(indexvalue)
l2=(23,44,55,66)
print(max(l2))
print(min(l2))
print(sum(l2))


