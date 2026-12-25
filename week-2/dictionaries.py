#dictionaries in python 
# A dictionary is a collection of key-value pairs. Each key is unique and maps to a specific value. Dictionaries are mutable, meaning you can change their content without changing their identity.

# 1- creating a dictionary

dict = {
    "Name": "Shaksham",
    "Age": 20,
    "Gender": "Male",
    "City": "Pilkhuwa"
}
print(type(dict))
print(dict)

# 2- List and Tuple can be used as dictionary values

info = {
    "Name": "Shaksham",
    "Subjects": ["Physics", "Chemistry", "Maths"],
    "Address": ("123 Main St", "Pilkhuwa", "UP")
}
print(info)

# 3- Access value in dictionary using key

print(dict["Name"])

# we can also acess the values of list and tuple using index

print(info["Subjects"][0]) # Output: Physics
print(info["Address"][0]) # Output: 123 Main St

# 4- Adding and updating key-value pairs in a dictionary

dict["Age"] = 21  # Updating an existing value

dict["Email"] = "shakshamksharma@gmail.com"  # Adding a new key-value pair
print(dict)

# 5- Nested dictionaries

Student = {
    "Name" : "Vijay",
    "Marks" : {
        "Physics" : 88,
        "Chemistry" : 92,
        "Maths" : 95,
    }
}
print(Student)
print(Student["Marks"]["Physics"]) # Output: 88

# 6- Dictionary methods

# A- .key() returns all keys 
print(dict.keys()) 

# B- .values()  retuns all values of        
print(dict.values())

# C- .items() it returns all keys and values in pairs as tuples
print(dict.items())

# D- .get("keys") returns the key acc to value 
print(dict.get("name"))

# E- .update(new dict) inserts the specified items to the dictionary 
dict.update({"Hobbie" : "Poker"})
print(dict)


# PRACTICE QUESTIONS -------------------------------------------\/


#Practice question 1 - Store following word meanings in a python dictionary: 
#table - a piece of furniture
#cat - a small animal

Dictionary = {"table" : "a piece of furniture" , "list of facts and figures"
        "cat" : "a small animal",      
}
print(Dictionary)
# OUTPUT - 'table': 'a piece of furniture', 'list of facts and figurescat': 'a small animal '}




#Prac2: WAP to enter marks of 3 subjects from the user and store them in a dictionary. 
# Start with an empty dictionary & add one by one. Use subject name as key & marks as value.

Marksheet = {}
Marksheet["Maths"]=float(input("Your marks in Maths:"))
Marksheet["Physics"]=float(input("Your marks in Physics:"))
Marksheet["Chemistry"]=float(input("Your marks in Chemistry:"))
print("Your marks are as:", Marksheet)


