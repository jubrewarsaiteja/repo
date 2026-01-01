"""info = {
    "name" : "Saiteja",
    "key" : "value",
    "age" : 18,
    "isDefault" : True,
    "Subjects" : ["Science","English"],
    "Enroll" : ("Tuple","True"),
    100.99 : 200.99
}"""
#print(info["name"])
#print(info["Subjects"])
#print(info["age"])#
"""info["name"] = "Shiva"# overwrites
info["surname"] = "sai"
print(info)"""
#empty Dictionary
"""null_dict ={}
null_dict["name"] = "Ram"
print(null_dict)"""

# nested dictionary
"""student = {

    "name" : "Sai",
    "subjects" : {
        "chem" : 95,
        "Math" : 100,
        "phy" : 98
    }
}

print(student)# prints whole dictionary
print(student["subjects"]) # prints subjects dictionary
print(student["subjects"]["Math"])# prints value of the key math."""


"""student = {

    "name" : "Sai",
    "subjects" : {
        "chem" : 95,
        "Math" : 100,
        "phy" : 98
    }
}
print((student.keys()))# prints name and subjects keys.
print(list(student.keys()))#prints name and subjects keys, only as list.
print(len(student))# prints total  number of keys.
print(student.values())# prints all values which are in the dictiniory.
print(list(student.values()))# prints all values ,only as list.
print(student.items())#prints all keys and values in form of tuple.
print(list(student.items()))#
pairs = list(student.items())#
print(pairs[0])#
print(student["name"])# prints Sai
print(student.get("name"))# prints Sai
#print(student["name2"])# returns error
print(student.get("name2"))# no error -> None it will return.
student.update({"city" : "delhi"})
print(student)"""

#sets 
"""collection = {1,2,2,3,2,3,4}
print(collection)
print(type(collection))  
print(len(collection))"""

"""division = set()
division.add(10)
division.add(20)
division.add(10)
division.add("Sai")
division.add(99.9)
division.remove(20)
#division.add([2,4,6,7])# we cannot use lists in sets
division.add((2,3,4,5))
division.clear()
print(len(division))"""

"""collection = {1,2,3,45,65,78}
print(collection.pop())# will remove any random number from the set
print(collection.pop())"""

"""set1 = {1,2,3,4,5}
set2 = {1,4,5,7,8}
print(set1.union(set2))# combines both set values and returns new set.
print(set1.intersection(set2))# combines common values and returns new set.
print(set1)
print(set2)"""

#practice questions
#store the following word meanings in a python dictionary
#table : "a piece of furniture", " list of facts & figures"
#cat : "a small animal"
"""dict = {
    "cat" : "a small animal",
    "table" : ["a piece of furniture","list of facts and figures"]
}
print(dict)"""

# You are given a list of subjects for students.Assume one classroon is required for 1 student.How many classrooms are needed by all students.
"""subjects  = {
    "Python", "java", "C++", "Python", "javascript", "java", "Python", "java", "C++", "C"
}
print(subjects)
print(len(subjects))"""

#WAP to enter marks of '3' subjects from user & store them in a dictionary.Start with an empty dictionary & add one by one.Use subject name as key & marks as value.
"""marks = {}

x = int(input("enter phy : "))
marks.update({"phy" : x})

y = int(input("enter Math : "))
marks.update({"Math" : y})

z = int(input("enter Chem : "))
marks.update({"Chem" : z})

print(marks)"""

#figure out a way to store 9 and 9.0 as seperate values in the set (You  can  take help of built in data types).
#Method - 1
"""values = {"9.0", 9}
print(values)
#Method- 2
values = {
    ("float",9.0),
    ("int",9)
}
print(values)"""



           
