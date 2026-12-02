# #Part1- Questions of conditional statements  
# #Q1. Positive, Negative, or Zero Write a program that takes a number from the user and prints whether it is positive, negative, or zero. 



# num=int(input("Enter a Number : "))
# if num==0:
#     print(f"number is  {num}")
# elif num<0:
#     print(f"{num} is a negative number")
# elif num>0:
#     print(f"{num} is a positive number")


# # Q2. Even or Odd Take an integer as input and check whether it is ever odd.

# num=int(input("Enter a number : "))
# if num%2==0:
#     print(f"{num} is a even number")
# else :
#     print(f"{num} is a odd number")



# Q3. Voting Eligibility Ask the user for their age. Print "Eligible to vote"if the age above; otherwise print "Not eligible to vote"
    
# age=int(input("Enter your age :"))
# if age>=18:
#     print("you are eligible to vote ")
# else:
#     print("not eligible to vote ")


# Q4. Largest of Two Numbers Take two numbers from the user and print the larger number Also handle the case where both numbers are equal.  

# num1=int(input("Enter first Number :"))
# num2=int(input("Enter sec Number :"))

# if num1>num2:
#     print(f"{num1} is grater than {num2} ")
# elif num2>num1:
#     print(f"{num2} is grater than {num1}")
# else:
#     print(f"{num1} and {num2} are equal")


# Q5. Largest of Three Numbers Take three numbers and print the largest one. 

# num1=int(input("Enter first number :"))
# num2=int(input("Enter sec number :"))
# num3=int(input("enter third number :"))

# if num1>num2 and num1>num3:
#     print(f" first number  is grater {num1}")
# elif num2>num1 and num2>num3:
#     print(f" sec number is grater {num2}")
# elif num1==num2 == num3:
#     print("All number  are equall")
# else:
#     print(f"third number is grater {num3}")


# Q6. Pass or Fail Ask the user for marks out of 100. Print "Pass" if marks are above; otherwise print "Fail" 

# marks=int(input("Enter your marks : "))
# if marks>=40 and marks<=100:
#     print(f"{marks} you are promoted :")
# elif marks<=33 and marks>=0:
#     print(f"{marks} sorry doo hard work")
# else:
#     print("Invaild input")