
# FUNCTIONS IN PYTHON

# 1. Creating a Function
# A function is a block of reusable code that performs a specific task.

def greet():
    print("Hello! Welcome to Python.")


# 2. Calling a Function
# Calling a function means executing the function.

greet()
greet()


# 3. Function with Parameters
# Parameters are variables written inside the function definition.

def welcome(name):
    print("Welcome", name)

welcome("Shaksham")


# 4. Arguments in Functions
# Arguments are values passed to a function when it is called.

def student_info(name, age):
    print("Name:", name)
    print("Age:", age)

student_info("Shaksham", 22)


# 4.1 Positional Arguments
# Values are passed according to their position.

def introduction(name, city):
    print("Name:", name)
    print("City:", city)

introduction("Shaksham", "Delhi")


# 4.2 Keyword Arguments
# Values are passed using parameter names.

introduction(city="Delhi", name="Shaksham")


# 5. Return Values
# return sends a value back from a function.

def add(a, b):
    return a + b

result = add(10, 20)
print("Sum:", result)


# 5.1 Difference between print and return

def multiply(a, b):
    return a * b

answer = multiply(5, 4)
print("Multiplication:", answer)


# 6. Default Arguments
# A default value is used when no argument is provided.

def country(name, nation="India"):
    print(name, "is from", nation)

country("Shaksham")
country("John", "USA")


# 7. Scope of Variables

# 7.1 Local Scope
# A variable created inside a function has local scope.

def my_function():
    message = "Hello Python"
    print(message)

my_function()


# 7.2 Global Scope
# A variable created outside a function has global scope.

name = "Shaksham"

def show_name():
    print(name)

show_name()


# 7.3 Global Keyword
# The global keyword allows us to modify a global variable inside a function.

count = 10

def update_count():
    global count
    count = 20

update_count()
print("Updated count:", count)


#Practice questions ---------------------

#pq 1= waf to print the length of a list (list is the parameter)
def length_of_list(list):
    print(len(list))
numbers=[1,2,3,6,5,8,7]
length_of_list(numbers)

#pq 2- waf to print elements of a list in a single line (list is the parameter )
def line(list):
    for item in list:
        print(item, end=' ')
line(numbers)
print("\n")

#pq 3- waf to find the factorial of n (n is the parameter)
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
n=int(input("Enter a number to find its factorial: "))
print("The factorial of", n, "is", factorial(n))

#pq 4- waf to convert USD to INR
def usd_to_inr(usd):
    inr = usd * 93.82
    return inr
usd = float(input("Enter amount in USD: "))
print("Amount in INR:", usd_to_inr(usd))