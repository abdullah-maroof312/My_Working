#DAILY PYTHON PRACTICE

#DAY 1 
#Ex 1
#PROGRAM 1
city = "Lahore"
print(city)
print("\n-----------------------")

#program 2
num1 = 15
num2 = 7
print("Sum: ",num1+num2) #sum
print("Difference: ",num1-num2) #difference
print("Product: ",num1*num2) #product
print("Division: ",num1/num2) #division
print("\n-----------------------")

#program 3
firstname = "Abdullah"
Secondname = "Maroof"
print(firstname," ",Secondname)
print("\n-----------------------")

#program 4
fruits = ["apple","banana","grapes","orange","mango"]
print(fruits)
print("\n-----------------------")

#program 5
marks = {"English":60,"Mathematics":70,"Computer":56,"Physics":67}
print(marks)
print("\n-----------------------\n\n")

#Ex 2
#program 1
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter First Number: "))
print("Sum: ", num1 + num2)
print("Subtraction: ", num1 - num2)
print("Multiple: ", num1 * num2)
print("Division: ", num1 / num2)
print("Floor Division: ", num1 // num2)
print("Modulus: ", num1 % num2)
print("Exponentiation: ", num1 ** num2)
print("\n-----------------------")

#program 2
print("Remaindar", 123//7)
print("\n-----------------------")

#program 3
pi = 3.14
r = 5
Area = pi * (r**2)
print("Area of Circle: ",Area)
print("\n-----------------------")

#program 4
print(((5+3)**2)-7*2)
print("\n-----------------------")

#program 5
base = int(input("Enter Base: "))
exponent = int(input("Enter Exponent: "))
power = base**exponent
print("Power: ",power)
print("\n-----------------------\n\n")

#ex 3
#program 1
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
if num1 == num2:
    print("Both numbers are equal.")
else:
    print("Both numbers are not equal.")
print("\n-----------------------")

#program 2
num = int(input("Enter a number: "))
if num < 0:
    print(f"{num} is Negative")
elif num > 0:
    print(f"{num} is Positive")
else:
    print(f"{num} is Zero")
print("\n-----------------------")

#program 3
my_age = int(input("Enter My Age: "))
friend_age = int(input("Enter Friend's Age: "))
if my_age > friend_age:
    print("I am elder")
elif my_age == friend_age:
    print("We both age is same")
else:
    print("My Friend is elder")
print("\n-----------------------")

#program 4
marks = int(input("Enter the marks: "))
if marks >= 50:
    print("Student is passed")
else:
    print("Student is failed")
print("\n-----------------------")

#program 5
num = int(input("Enter a Number: "))
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")
print("\n-----------------------\n\n")

#ex 4
#program 1
age = int(input("Enter your age: "))
if age > 18 and age < 65:
    print("Your age is inclusive.")
print("\n-----------------------")

#program 2
subject1_marks = int(input("Enter Subject 1 Marks: "))
subject2_marks = int(input("Enter Subject 2 Marks: "))
if subject1_marks > 50 and subject2_marks > 50:
    print("Both Subjects marks are above 50")
print("\n-----------------------")

#progeam 3
temperature = int(input("Enter your Temperature: "))
if temperature < 0 or temperature > 40:
    print(f"Your Temperature is {temperature}")
print("\n-----------------------")

#program 4
num = int(input("Enter a Number: "))
if not(num % 5 == 0):
    print("Number is not divisble by 5")
print("\n-----------------------")

#program 5
username = input("Enter Username: ")
password = input("Enter Password: ")
if username == "admin" and password == "1234":
    print("Login Successfull")
print("\n-----------------------\n\n")

#ex 5
#program 1
x = 10
x += 3
print("x with +=: ", x)
x -= 5
print("x with -=: ", x)
x *= 4
print("x with *=: ", x)
x /= 2
print("x with /=: ",x)
print("\n-----------------------")

#program 2
colors = ['blue','yellow','red','green','purple']
print("red" in colors)
print("\n-----------------------")

#program 3
word = input("Enter a word: ")
print("a" in word)
print("\n-----------------------")

#program 4
a = [1,2,3,4]
b = [1,2,3,4]
print(a is b)
print("\n-----------------------")

#program 5
num = 50
num //= 6
print(num)
print("\n-----------------------\n\n")
