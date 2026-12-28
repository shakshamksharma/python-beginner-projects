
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
