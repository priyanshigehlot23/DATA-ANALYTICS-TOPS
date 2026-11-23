"""DICTIONARY : conatin data in key and value
syntax:
dict={
'KEY:VALUE
}"""
student={
    "name":"anjali",
    "subject":"pyhton",
    "score":89
}
print(student)
print(student["name"])

book={
    "title":"beacome A pyhton developer",
    "description":"top 10 tips and tricks for pyhton",
    "publicationyear":2026,
    "price":150
}
print(book)
#access key wise value 
print(book["publicationyear"])
print(book.get("price"))
#update dictionary
book["publicationyear"]=2027
print(book)