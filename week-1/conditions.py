#conditions in python

marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >=90:
  print("Grade: A")

elif marks >=80 and marks < 90:
    print("Grade: B")

elif marks >=70 and marks < 80:
    print("Grade: C")

else:
   print("Grade: D")