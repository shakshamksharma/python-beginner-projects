# List in python 
# A list is a built-in data type that stores multiple items in a single variable.

# 1- Creating a list
list1 = ["hello world" , "python" , "developer" , "shakhsam"]
print(type(list1))
print(list1)

#1.1- List can store different types of data (int , float , str , boolean etc )
list2 = [6666, 3.99 , "shakhsam" , True ]
print(list2)

# 1.2- len() returns the number of elements in a list
print(len(list2))



# 2- Indexing in List  , indexing in python list starts from 0 
# eg in list1
#      0           1             2               3 
# hello world  , python   ,   developer   ,   shakhsam
print(list1[2]) #output = developer 



# 3- String vs List
# Strings are immutable, so their characters cannot be changed directly.
# Lists are mutable, so their elements can be changed or updated.
list3 = [ "vikky" , 21 , "Pune" , 86.76 ]
print(list3[2])  #Output = Pune
list3 [2] = "Delhi"
print(list3[2])   #OUTPUT = Delhi
print(list3) 


# 4- Slicing in list

# Syntax: list_name[starting_index : ending_index]
# Ending index is not included.
list4  = [22, 34, 48, 68 , 95 , 76 , 89 ]
print(list4[ 1 : 4])  #OUTPUT - [34, 48, 68]

#4.1- If their is no starting index then it counted index as 0
print(list4[ : 4]) #OUTPUT - [22, 34, 48, 68]

#4.2- If their is no ending index then slicing goes till last index of a list
print(list4[ 1 : ])   #OUTPUT - [34, 48, 68, 95, 76, 89]

#4.5- Negative indexing in list
print(list4[ -3 : -1 ])  #OUTPUT - [95, 76]

#4.6-  No starting index in negative indexing
print(list4[  : -1]) #OUTPUT - [22, 34, 48, 68, 95, 76]

#4.7-  No ending index in negative indexing
print(list4[ -3 : ]) #OUTPUT - [95, 76, 89]


# 5- Methods in List
list5 = [78 , 26 , 84 , 95 , 53 , 26]

#A- .append()  add the element which writes in parenthesis
list5.append(80)
print(list5) # OUTPUT -  [78, 26, 84, 95, 53, 26, 80]

#B- .sort() sort the elements in ascending order 
list5.sort()
print(list5)  # OUTPUT - [26, 26, 53, 78, 80, 84, 95]

#C- .sort(reverse=True) sort elements in descending order
list5.sort(reverse=True)
print(list5) #OUTPUT -   [95, 84, 80, 78, 53, 26, 26]

#D- .reverse() reverses the order of elements in the list
list5.reverse()
print(list5)  #OUTPUT - [26, 26, 53, 78, 80, 84, 95]

#E- .insert() insert the elements
list5.insert(2,77)  #we have to write 2 values 1- on which indexing we want to insert 2- element value
print(list5)
#output - [26, 26, 77, 53, 78, 80, 84, 95]

 #f- .remove()  remove the very first occurence of element
list5.remove(26)
print(list5)  #OUTPUT -  [26, 26, 77, 53, 78, 80, 84, 95]

#G- .pop() removes and returns the element at the specified index
list5.pop(3)
print(list5) #OUTPUT - [26, 77, 53, 80, 84, 95]



# PRACTICE QUESTIONS ---------------

#Practice Questions 1 : WAP to ask the user to enter names of their 3 favourite movies & store them in a list.

Movie1 = input("Enter Movie 1 :")
Movie2 = input("Enter Movie 2 :")
Movie3 = input("Enter Movie 3 :")

Movie = [Movie1 , Movie2, Movie3 ]
print("your 3 favourite movies are: ", Movie)

# OUTPUT
# Enter Movie 1 :Avatar
# Enter Movie 2 :Avengers
# Enter Movie 3 :Lucy
# your 3 favourite movies are:  [('Avatar',), ('Avengers',), ('Lucy',)]