#pq 1- 

movie1 = input("Enter name of movie 1: ")
movie2 = input("Enter name of movie 2: ")
movie3 = input("Enter name of movie 3: ")

movies =[movie1, movie2, movie3]
print(movies)
 
#pq 2- 
numbers = input("enter numbers:   ")
reverse = numbers[::-1]

if numbers == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")