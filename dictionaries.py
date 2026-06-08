# d1={
#     "First Name":"Bhavya",
#     "Last Name":"Reddy",
#     "Age":29,
#     "Gender":"F"

# }
# print(d1["Last Name"])
# d1["City"]="Noida"
# d1["Age"]=28
# print(d1)

# Exercise 1: Perform basic dictionary operations
d1={
     "First Name":"Bhavya",
     "Last Name":"Reddy",
     "Age":29,
     "Gender":"F"

 }

d1["Profession"]="Doctor"  # adding new key value pair
print(d1)

d1["Age"]=27  #modified
print(d1)

d1["city"] = "Bangalore"
print(d1["city"])
# Exercise 2: Perform dictionary operations
# Remove Key-Value Pair : Remove the profession key-value pair from the dictionary.
del d1["city"]
print(d1)
# Get Items (Key-Value Pairs): Print all key-value pairs (items) in the dictionary.

# Check if Key Exists in the dictionary
print("age" in d1)
#print(d2)

# Exercise 3: Dictionary from Lists
l1=["Name","age","city","ID"]
l2=["Bhavya","29","Bangalore",234567]

my_dict= dict(zip(l1,l2))
print(my_dict)

# Exercise 4: Clear Dictionary
#my_dict.clear()
#print(my_dict)
# Exercise 5: Merge two Python dictionaries into one
d3 = {**d1,**my_dict}
print(d3)
# Exercise 6: Count Character Frequencies
Name="Bhavya"
d4={}
for i in Name:
    if i in d4:
        d4[i]+=1 #"a":2

    else:
        d4[i]=1 #"B":1
print(d4)


# Exercise 7: Access Nested Dictionary
nested_student_dict = {
    "class": {
        "student": {
            "name": "Jessa",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(nested_student_dict["class"]["student"]["name"])

# Exercise 8: Print the value of key ‘history’ from nested dict
print(nested_student_dict["class"]["student"]["marks"]["history"])

# Exercise 9: Modify Nested Dictionary
nested_student_dict["class"]["student"]["marks"]["physics"]=100
print(nested_student_dict["class"]["student"]["marks"]["physics"])
# Exercise 10: Initialize dictionary with default values

employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
#Expected output:

#{'Kelly': {'designation': 'Developer', 'salary': 8000}, 'Emma': {'designation': 'Developer', 'salary': 8000}}

var = dict.fromkeys(employees,defaults)
print(var)