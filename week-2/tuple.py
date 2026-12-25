#Tuple in python
# A built in data type that lets us create immutable sequence of values

# 1- Creating a Tuple
tup1 = (87,67,98,65,44)
print(type(tup1))
print(len(tup1))
print(tup1)

# We cannot add, remove, or update elements in a tuple.
# eg-  tup1[1]= 76
# print(tup1)  # output error - TypeError: 'tuple' object does not support item assignment

#1.2- Empty Tuple
tup2=()
print(type(tup2))  #OUTPUT - <class 'tuple'>
print(tup2)  #OUTPUT - ()

#1.3- For single value in tuple use comma , at the end otherwise system treats as a integer
tup3 = (2)
print(type(tup3))   #OUTPUT - <class 'int'>
print(tup3)

tup4= (2,)
print(type(tup4))   #OUTPUT -  <class 'tuple'>
print(tup4)

#Both tup3 and tup4 gives different results but tup3 is no longer a tuple but just an integer value(could also be stringe or float depending on what you wrote) under the name of tup3.


# 2- Slicing in tuples
#slicing in tuples is as same as slicing in list

tup5 = (11,45,98,56,34,92,23)
print(tup5[2:6]) #OUTPUT -(98, 56, 34, 92)


# 3- Methods in Tuples

tup6 = (27 , 45 , 67 , 94, 23 , 98 , 76,23,  45 , 77 , 23)

# .index() returns the index of the first occurrence of an element.
print(tup6.index(23)) #OUTPUT - 4

#B- .count() count the element occurence
print(tup6.count(23)) #OUTPUT - 3



#practice question

#Practice question 1:
#  WAP to count the number of students with the "A" grade in the following tuple. 
# Store the above values in a list & sort them from "A" to "D".

Grade=["C","D","A","A","B","B","A"]
print(Grade.count("A"))
Grade.sort()
print(Grade)

#OUTPUT - ['A', 'A', 'A', 'B', 'B', 'C', 'D']