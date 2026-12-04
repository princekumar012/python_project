age = 3
print(age)
print(type(age))

cgpa = 8.4
print(cgpa)
print(type(cgpa))

name = "prince"
print(name)
print(type(name))

is_completed = True # can also be False
print(is_completed)
print(type(is_completed))

# Tuples practice

myTuples=(10,20,"prince",50.4,True,None,"prince","chhaya","sunny","ronit","sarfraz","sanu","krishna")
print(myTuples)
print(myTuples[1::2]) # It is used to slicing the values
print(myTuples[-3::-2]) #  If we have to see values from backword then we neg. do slicing.
print(myTuples[6]) # To access the value
print(myTuples.count ("prince")) # It is used to find duplicate values
print(len(myTuples)) # It is used to access the length of the tuples.

# set Practise

myset={10,40,"laptop","Mouse","laptop"}
print(type(myset)) # It is use check the type of list
print(myset) #  It is used to view the set.
print(len(myset)) # It is to check the size of the list
print(myset[3])
print(id(myset)) # It is uesd to check the location memory in thee ram

myset.add("mango") # It is used to add one data inside the list
print(myset)

myset.remove("laptop") # It is used to remove on data inside the list
print(myset)

myset.update(["prince","sunny","chhaya","sanu","ronit"]) # it is used to add multipule data inside the list
print(myset)

myset.difference_update(["prince","ronit","sunny"]) # It is uesd to delete data from the list
print(myset)
myset -= {"prince","chhaya"} # It is uesd to delete data inside the list
print(myset)

myset.pop()  # delete the first index only
print(myset)


myset2 = {12,11,"prince", "sunny"}
print(myset2)
myset2.add("Ronit") # for add single data in a list
myset2.update(["sunny","ronit",50, 94, 93 ])
print(myset2) # for add multi. data in a list


myset2.insert(0,"krishna") # 'set' object has no attribute 'insert'
print(myset2)  

myset2.clear() # It removes every single element from the set
print(myset2)

a = {10,12,43,50,28}
b = {13,43,50,47,98}

print(a.union(b)) # It gives all numbers from set a and b (and it foes not give duplicate number).

print(a.intersection(b)) # It gives only duplicate values from the set.

print(a.difference(b)) # It gives uncommon data.


#  Practice Dictinaries

students = {
    "name"   : "prince",
    "course" : "Datascience",
    "age"    : 21,
    "martitalstatus": False,
    "phoneNumber" : 7764872632
}
print(students["age"])

students["city"] = "Jamshedpur" # To add data inside the dictinaries

students["phoneNumber"] = 7070737120 # To update data inside the dictinaries
print(students)

students.pop("martitalstatus") # To delete the key values inside the dictinaries
print(students)

student = [{
    "name"   : "prince",
    "course" : "Datascience",
    "age"    : 21,
    "martitalstatus": False,
    "phoneNumber" : 7764872632
},{
    "name"   : "sarfraz",
    "course" : "webd",
    "age"    : 25,
    "martitalstatus": True,
    "phoneNumber" : 9764859473
},{
    "name"   : "ronit",
    "course" : "Datascience",
    "age"    : 22,
    "martitalstatus": True,
    "phoneNumber" : 7764823974
}]

# print(student)
for student in student:
    for key, value in student.items():
        print(key,value)
    print("------")
    