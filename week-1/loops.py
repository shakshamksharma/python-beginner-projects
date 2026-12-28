#loops in Python
# Loops are used to repeat instruction , they are of 2 types , 1- while loop , 2- for loop

# 1- While Loop
#While loop repeat certain instruction untill given condition is true 

i = 1
while i <= 5:
    print("Shaksham")
    i +=1

#Examples -

# We can also print interger value 
j = 1
while j <= 10:
    print(j)
    j += 1
print("Loop Ended")

# We can also reverse the loops
k =10
while k>=1:
    print(k)
    k-=1
print("loop ended")


# PRACTICE QUESTION 01 -  Print numbers from 1 to 100 using a while loop.
l = 1
while l<= 100:
    print(l)
    l+=1
print("loop ended")

# PRACTICE QUESTION 02 -  Print numbers from 100 to 1 using a while loop.
m = 100
while m >= 1:
    print(m)
    m-=1
print("loop ended")

# PRACTICE QUESTIONS 03 -  Print the multiplication table of n using a while loop.
n = int(input("Enter a number : "))
i = 1
while i<=10 :
    print(n*i)
    i+=1

#Practice question 4: Print the elements of the following list using a loop: [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
numbers = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
i = 0
while i <  (len(numbers)):
    print(numbers[i])
    i+=1

#Practice question 5: Search for a number x in this tuple using loop: [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81,100 )
x = int(input("enter a number for search : "))
i = 0
while i <(len(nums)):
    if nums [i] == x:
        print("found at index" ,  i)
    else:
        print("finding ....")
    i +=1


# 2 - Break and Continue keywords in loops
#A- Break - Break keyword is used to terminate the loop prematurally

#example of break statement
i = 1 
while i <= 6:
    print(i)
    if i==3:
        break
    i+=1    
print("end of the loop")
# #OUTPUT - 1
# 2
# 3
# end of the loop

# #B- Continue - Continue keyword is used to terminates execution in current iteration & continue execution of the loop with the next iteration
# #example of  continue statement

i = 0
while i <= 10:
    if i == 3:
        i += 1
        continue
    print(i)
    i += 1


# 3 - For Loop
#For loops are used to iterate over a sequence (like a list, tuple, or string list = [1,2,3]

#for loop in list
numbers = [1,2,3,4,5]
for items in numbers:
#items is a variable ,  in is a keyword , nums is the name of list
    print(items) # this will print each items  in nums (list) one by one 
else:
    print("end") # after print nums this print end 

#for loop in tuple
heros = ("batman" , "ironman" , "superman" , "thor" , "spiderman")
for items  in heros:
    print(items) #only list name is change
else:
    print("End")

#for loop in str
chr = "shakshamksharma"
for char in chr:
    print(char)
else:
    print("end")
# else is optional

#example  of for loop

#ex-1 print the numbers of the following list by using a loop 
nums = [1,4,9,16,25,36,49,64,81,100]
for val in nums:
    print(val)
else:
    print("End of the Loops")


#ex-2 search a no.x in this tuple using loop 
tup = (1,4,9,16,25,36,49,64,81,100,)
x = int(input("enter a number for search  : "))
idx = 0
for val in tup :
    if(val == x) :
        print ("Found at index" , idx)
    else:
        print("entered no is not in tuple")
    idx +=1

# Range function
# Range function is used to generate a sequence of numbers, starting from 0 by default, and ending at a specified number. 
# It can also take a step value to specify the increment between each number in the sequence.
# their are three ways of writing a range function

# 1-
for val in range(10): #range(stop)
    print(val)  # This will print numbers from 0 to 9

# 2-
for i in range (2,10): #range (start, stop)
    print(i)  # This will print numbers from 2 to 9

# 3-
for i in range (1,10,2): #range(start , stop , step )
    print(i) # This will print odd numbers from 1 to 9 (1, 3, 5, 7, 9)  



#Pass statement 
# pass statement is a null statement that does nothing. It is used as a placeholder for future code.
for val in range(10):
    pass # This loop does nothing, but it is syntactically correct.


#Nested Loops
#When a loop is written inside another loop, it is called a nested loop.
#Example of Nested Loops:
print("Example of Nested Loops:")
for i in range(1, 4):  # Outer loop
    for j in range(1, 4):  # Inner loop
        print(f"i = {i}, j = {j}") #f-string is used for formatted string literals. In this case, it prints the values of i and j in a formatted way.
    print("End of inner loop for i =", i) # This will execute after the inner loop completes for each i




#practice question 1 - write even no form 1 to 50 by using range function 
for i in range(0,51,2):
    print(i)


#practice question 2 - print  the  multiplication table of a no. n
n = int(input("enter a number : "))
for i in range (1,11):
    print( i*n )


#practice question 3- wap to find the sum of first  n no (using while)
n = int(input("enter number : "))
sum = 0
i = 0
while i<=n:
    sum += i
    i += 1
print("total sum =", sum)
#output - enter number : 10
# total sum = 55


#practice question 4- wap to find the factorial of first n no. (using for)
n = int(input("enter number : "))
fact = 1
for i in range(1 , n+1):
    fact *= i
print("factorial = ", fact)
#enter number : 4
# factorial =  24
