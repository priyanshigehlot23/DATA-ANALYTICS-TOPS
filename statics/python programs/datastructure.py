"DATA STRUCTURES"
"LIST"



list1=[1,23,45,55,'hello']
print(list1)
list1.append(19)
print(list1)
list1.insert(1,'22')
print(list1)
print(len(list1))

'ARRAY'
array1=[77,23,45,66]
print(array1)
array1.sort()
print(len(array1))

'TUPLE CAN noT MODIFY, in orderd form'
tuple1 = (23,"hello",4 ,56)
print(len(tuple1))
print(tuple1[3])
tuple2 = (23,44,55,66)
add=tuple1+tuple2
print(add)

'SET unorderd'

set1={1,2,44,55,"hello",7.8}
set1.add("sunday")#to add one single value
print(set1)
set1.update("we",'33','66')#more than one value
set1.remove(1)
print(set1)
set2={1,2,3}
set3={3,4,5}
print(set2.union(set3))#{1, 2, 3, 4, 5}
print(set2.intersection(set3))#{3}
print(set2.difference(set3))#{1, 2}

