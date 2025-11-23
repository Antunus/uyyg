my_dict={}
my_dict={1:"apple",2:"ball",3:"cat"}
my_dict={'Name':"John",1:[2,4,3]}
my_dict={"Name":"John","Age":25,"City":"New York"}
print(my_dict["Name"])
print(my_dict.get("Age"))
my_dict["Age"]=26
print(my_dict)
my_dict["Country"]="USA"
print(my_dict)4
my_dict.pop("City")                                     
print(my_dict)
print("Country :",my_dict.get("Country"))
my_dict.clear()
print(my_dict)
