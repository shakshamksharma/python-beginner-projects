# STRING IN PYTHON
#sting is a data type that stores a sequence a character

# 1- Creating A String
str1 = "shaksham"
print(type(str1)) #OUTPUT - <class 'str'>
print(str1) #OUTPUT - shaksham

#1.1- \n is used for next line 
str2 = "hii \nMyself Shakshm \nI am 21 years old"
print(str2)
 #OUTPUT - hii 
# Myself Shakshm 
# I am 21 years old

#1.2- \t is used for tab space
str3= "I am \t 21 years old"
print(str3) #output - I am     21 years old

#1.3 - Concatenation use for adding 2 string 
str4= "Shaksham" 
str5= "Sharma "
print(str4+str5) #OUTPUT - ShakshamSharma 

#1.4 - len() is used to print the lenght of a string including space
print(len(str3)) #Output - 19 


# 2- Indexing in String 
#indexing is used to access the elements of a string indexing starts from 0 
#eg -   0      1        2         3        4
 #      h       e        l         l        o
 
str6 = "HELLO WORLD"
print(str6[2]) #OUTPUT - L

#only access of elements is available in the form of indexing 

# 3- Slicing in string 
print(str6[1:4]) #output - ELL

# negative indexing in slicing 
print(str6[-3:-1]) #output - Rl


# 4- Methods in String
str7 = "shaksham k sharma"

#A- .endswith() return true if string ends with sub-string
print(str7.endswith("ma"))
#Output - True

#B- .capatalize() capatalize 1st character of string
print(str7.capitalize()) 
#OUTPUT - Shaksham k sharma

#C- .replace() replace old value with new
print(str7.replace("h" , "a"))
#OUTPUT - saaksaam k saarma

# .find() returns the index of the first occurrence of a substring.
print(str7.find("a")) #OUTPUT - 2

#E- .count("") return total times of word that comes
print(str7.count("a")) #OUTPUT - 4


# PRACTICE QUESTIONS 

# PQ 1 - wap to input user's first name and print its lenght 

name = input("Enter your name here : ")
print(len(name))
#OUTPUT - Enter your name here :shaksham k sharma
17

# PQ 2 - wap to find the occurence of o in Pneumonoultramicroscopicsilicovolcanoconiosis
strpq2 = "Pneumonoultramicroscopicsilicovolcanoconiosis"
print(strpq2.count("o"))
#output - 9 