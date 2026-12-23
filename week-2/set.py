# Sets in python 

# 1- making a set
collection1 = {1,2,3,4 }
print(type(collection1))
print(collection1)

# 1.1 Set ignores duplicate value (repeated elements stored only once )
coll2 = {1,2,3,4,4,4, "hello", "world" , "hello" } 
print(coll2)  # output = {1,2,3,4 , hello , world }

# 1.2 length of set also ignores duplicated items / value 
print(len(coll2))

# 1.3 # Sets can store hashable elements. Lists and dictionaries cannot be stored directly in a set.
# Tuples can be stored if all their elements are hashable. 
coll3 = {1,2,3, "hello" , 3.99 ,(2,3,4) , "python"  , "sets"}
print(coll3)


# 2 - Empty set (Null)
coll4 = set() #empty set syntax
print(coll4)
print(type(coll4))


# 3- Methods in set

# A- .add() add an element in a set
coll4.add(6) #int
coll4.add("Shaksham") #string
coll4.add((1,2,3)) #Tuple
coll4.add(3.889) #float
print(coll4)

# B- .remove() remove an element in a  set
coll4.remove(6)
print(coll4)

# C- .clear() clear/empty the set
print(len(coll4)) # before clear length of set (coll4) = 3
coll4.clear() 
print(len(coll4)) # after clear  length of set (coll4) = 0

# D- .pop()  removes any one element from the set.
print(coll3.pop())
print(coll3.pop())

# E- .union() combines both set value and return new set
print(coll3.union(coll2))

# F- .intersection combines only common values and return new
print(coll3.intersection(coll2))



# PRACTICE QUESTIONS ___________________------------

#Practice Question 1 -  You are given a list of subjects for students.
# Assume one classroom is required for 1 subject. How many classrooms are needed by all students?
# Subjects={"python", "java", "C++", "python", "javascript", "java", "java", "C++", "C", "python"}

Subjects={"python", "java", "C++", "python", "javascript", "java", "java", "C++", "C", "python"}
print(Subjects)
print(len(Subjects))



#Prac2: Figure out a way to store 9 & 9.0 as separate values in the set.\

Set={"9",9.0}
print(Set)
