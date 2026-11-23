"""NESTED DICTIONARY
expected output:

students={
101:
{
  "name":"aaa",
  "subject":"python"
},
102:
{
  "name":"pyhton"
  "subject":"python"
},
103:
{
  name
}}

"""
main_dict={}
status=True
while status:
    sub_dict={}
    roll_no=int(input("enter roll no:"))
    name=input("enter name:")
    subject=input("enter subject:")

    sub_dict["name"]=name
    sub_dict["subject"]=subject
    main_dict[roll_no]=sub_dict
    print(main_dict)