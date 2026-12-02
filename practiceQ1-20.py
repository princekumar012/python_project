# #Part1- Questions of conditional statements  
# #Q1. Positive, Negative, or Zero Write a program that takes a number from the user and prints whether it is positive, negative, or zero. 



num=int(input("Enter a Number : "))
if num==0:
    print(f"number is  {num}")
elif num<0:
    print(f"{num} is a negative number")
elif num>0:
    print(f"{num} is a positive number")


# # Q2. Even or Odd Take an integer as input and check whether it is ever odd.

num=int(input("Enter a number : "))
if num%2==0:
    print(f"{num} is a even number")
else :
    print(f"{num} is a odd number")



# # Q3. Voting Eligibility Ask the user for their age. Print "Eligible to vote"if the age above; otherwise print "Not eligible to vote"
    
age=int(input("Enter your age :"))
if age>=18:
    print("you are eligible to vote ")
else:
    print("not eligible to vote ")


# # Q4. Largest of Two Numbers Take two numbers from the user and print the larger number Also handle the case where both numbers are equal.  

num1=int(input("Enter first Number :"))
num2=int(input("Enter sec Number :"))

if num1>num2:
    print(f"{num1} is grater than {num2} ")
elif num2>num1:
    print(f"{num2} is grater than {num1}")
else:
    print(f"{num1} and {num2} are equal")


# # Q5. Largest of Three Numbers Take three numbers and print the largest one. 

num1=int(input("Enter first number :"))
num2=int(input("Enter sec number :"))
num3=int(input("enter third number :"))

if num1>num2 and num1>num3:
    print(f" first number  is grater {num1}")
elif num2>num1 and num2>num3:
    print(f" sec number is grater {num2}")
elif num1==num2 == num3:
    print("All number  are equall")
else:
    print(f"third number is grater {num3}")


# # Q6. Pass or Fail Ask the user for marks out of 100. Print "Pass" if marks are above; otherwise print "Fail" 

marks=int(input("Enter your marks : "))
if marks>=40 and marks<=100:
    print(f"{marks} you are promoted :")
elif marks<=33 and marks>=0:
    print(f"{marks} sorry doo hard work")
else:
    print("Invaild input")

# Q7. Grade Calculator Take marks (0-100) and display a grade: 90-100,b  80-89, C for 70-79, D for 60-69, and F below 60. Handle invalid marks


marks=int(input("Enter your marks :"))

if marks<0 or marks>100:
    print("invaild marks ")
elif marks<=100 and marks>=90:
    print("you got grade \"A\" !")
elif marks>=80 and marks<=89:
    print("you got grade \"B\" !")
elif marks>=70 and marks<=79:
    print("you got grade \"C\" !")
elif marks>=60 and marks<=69:
    print("you got grade\"D\" !")
else:
    print("work hard ") 

# 
# Q8. Leap Year Ask the user for a year and check whether it is a leap year. A year is a leap year if i divisible 400, divisible by 4 but not by 100.
#
# 
  
l=int(input("Enter year :"))
if l%4==0:
    print(f"{l} is a leap year")
elif l%400==0:
    print(f"{l} is a leap year")
else:
    print(f"{l} is not a leap year")

# Q9. Divisibility Check Take a number and check whether it is divisible by both 5 and 11

div=int(input("Enter a Number :"))

if div%5==0 and div%11==0:
    print(f"{div} is divisible by both 5 and 11")
else:
    print(f"{div} is not divisible  by 5 and 11 ")

# Q10. Simple Login Ask for a username and password. Print "Login successful" only if the username is admin and the password python123. Otherwise show an appropriate error


user=input("Enter your user Name :")
pas=input("Enter your Password :")

if user=="admin" and pas=="python123":
    print("Login successful ! ")
elif user!="admin"and pas!="python123":
    print("sorry iss baar nhi hopyega byee ")
elif user!="admin":
    print("user name is incorrect ")
elif pas!="python123":
    print("password is incorrect")

# Q11. Vowel or Consonant Take a single alphabet character and check whether it is a vowel consonant. Handle nonalphabetic input. 

char=input("Enter a Alphabetic charater : ").lower()

if char in "aeiou":
    print(f"{char} is a Vowel ")
else:
    print(f" {char} is a consonant")

#Q12. Ticket Price Ask the users age. Ticket price for children under 5, ₩100 for ages 5-17, ₩200 for ages 18-59, and m150 for ages 60 above. 

age=int(input("Enter your Age :"))

if age>0 and age<5:
    print(f"{age} Age ticket price is zero ")
elif age>=5 and age<=17:
    print(f"{age}  Age ticket price is RS 100")
elif age>=18 and age<59:
    print(f"{age} Age ticket price is RS 200")
elif age<=150 and age>=60:
    print(f"{age} Age ticket price is RS 150")
else :
    print("Invaild Age ")

# Q13. Calculator Take two numbers and an operator (+,", ", /). Use conditional statements perform the calculation. Handle division by zero and invalid operators. 

num1=float(input("Enter first Number :"))
num2=float(input("Enter sec Number :"))
op=input("Enter a operator (+, - , * , / ):")
if op=="+":
    print(num1+num2)
elif op=="-":
    print(num1-num2)
elif op=="*":
    print(num1*num2)
elif op=="/":
    if num2!=0:
        result=num1/num2 
        print(result)
    else:
        print("Zero can't be div")
else:
    print("sorry waps se number daalo ")

# Q14. Temperature Advice Take temperature in Celsius. Print "Cold" below 15, "Moderate" from 15 to 29, and "Hot 30 above. 

temp=float(input("Enter temperature :"))

if temp<15:
    print(f"{temp}\u00b0C temperature is cold ")
elif temp>=15 and temp<=29 :
    print(f"{temp}\u00b0C moderate temp ")
else:
    print(f"{temp}\u00b0c temp hot ")

# Q15. Triangle Validity Take three side lengths. Check whether they can form a triangle. A triangle is valid if the sum of any two sides greater than the third side

a=int(input("Enter first side of triangle :"))
b=int(input("Enter sec side of triangle :"))
c=int(input("Enter thrid side of triangle :"))

if a+b>c and a+c>b and b+c>a:
    if a==b and b==c:
        print("Equilateral triangle")
    elif a==b or b==c or c==a:
        print("isosceles triangle")
    else:
        print("scalene triangle")
else :
    print("Not a valid triangle ")


# Q17. BMI Category Take weight kilograms and height metres Calculate BMI weight/ (height * height), then classify it: under 18.5 Underweight, below 25 Normal, below 30 Overweight, otherwise Obese. Validate positive inputs. 
    

weight=float(input("Enter your weight :"))
height=float(input("Enter your height  :"))

if height>0 and weight>0:
    bmi=weight/height**2
    print("Your BMI is :",round(bmi,2))
    if bmi<18.5:
        print("You are underweight !")
    elif bmi<25:
        print("You are Normal !")
    elif bmi<30:
        print("You are Overweight !")
    else:
        print("obesity")
else:
    print("Enter Valid height and weight")



# Q18. Electricity Bill Calculate a simple electricity billbased on units: frst 100 units at ₩5/unit, next 100 units at ₩7/unit, and units above 200 at 10/unit. Use if/lif/else. 

units=float(input("Enter Your units :"))
if units<0:
    print("Invild units :")
elif units<=100:
    bill=units*5
    print("Your bill is :",bill)
elif units<=200:
    bill=(100*5)+(units-100)*7
    print("Your bill is :",bill)
else :
    bill=(100*5)+(100*7)+(units-200)*10
    print("Your bill is :",bill)


# Q19. Discount Calculator Take a purchase amount. Apply a 10% discount for amounts of ₩5,000 or more, a 5% discount for amounts m2,000 or more, and no discount otherwise. Print the final amount. 


shopping=float(input("Enter Your bill amount :"))

if shopping>=5000:
    discount=shopping*10/100
elif shopping>=2000:
    discount=shopping*5/100

else:
    discount=0

finalAmount=shopping-discount
print("Your Final Amount :",finalAmount)

# Q20. Number Range Take an integer and classify it as: below 0, between 0 and 10 inclusive, betweer and 100 inclusive, above 100.

num=int(input("Enter Integer :"))
if num<0:
    print("below Zero")
elif num<=10:
    print("Number is Between 0 and 10 :")
elif num>10 and num<=100 :
    print("between 10 and 100")
else:
    print("Above 100 ")