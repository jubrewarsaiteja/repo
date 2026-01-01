"""name = input("name : ")
age = int(input("age : "))
price = float(input("price : "))
print("My name is", name, "age is", age, "price is", price)"""
# if statements

"""light = input("light : ")
if light == "red":
    print("Stop")
elif light == "yellow":
    print("Ready")
elif light == "green":
    print("Go")
elif light == "blue":  
    print("You can go now")  
else:
    print("light is broken") """ 
# if statements practice questions

"""marks = input("marks : ")

if(marks >= 90):
    print("A")
elif(marks >= 80 and marks < 90):
    print("B")
elif(marks >= 70 and marks < 80):
    print("C")
elif(marks >= 60 and marks < 70):
    print("D")
else:
    print("F") """

"""A = int(input("A : "))
G = input("M/F : ")
if((A == 1 or A == 2) and G == "M"):
    print("fee is 100")
elif((A == 3 or A == 4) and G == "F"):
    print("fee is 200")
elif(A == 5 and G == "M"):
     print("fee is 300")
else:
    print("no fee")  """

"""food = input("food: ")
print("sweet") if food == "cake" or food == "jalebi" else print("not sweet")"""

"""age = int(input("age : "))
vote = ("no", "yes") [age >= 18]
print(vote)"""

"""salary = float(input("salary : "))
tax = salary *(0.1, 0.2) [salary > 50000]
print(tax)"""

"""a = float(input("a : "))
b = float(input("b : "))
c = float(input("c : "))
si = (a*b*c)/100
print(si)"""

"""#arithmetic operators
a = 5
b = 10

print(a + b)# addition 
print(a - b)# subtraction
print(a * b)# multiplication
print(a / b)# division
print(a % b)# modulus, remainder
print(a // b)# floor division
print(a ** b)# exponention

# relational, comparision operators
x = 5
y = 10
print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)"""

"""# assignment operators
num = 10
num += 10
num -= 10
num *= 10
num /= 10
num %= 10
num //= 10
num **= 10
print("num : num")"""

"""# logical operators
a = 10
b = 5
print(not True)
print(not (a > b))

val1 = True
val2 = False
print(val1 and val2)
print(val1 or val2)
print((a > b) and (a < b))"""

"""# type conversion
a = 2
b = 3.5
sum = a + b #  2.0 + 3.5 = 5.5
print(sum)
# type casting
a = int("2")
print(type(a))
b = 3.14
b = str(b)
print(type(b))"""

"""val = (input("enter some value : "))
print(type(val) , val)# it will consider input as string"""

"""int("5")
val = float(input("enter some value : ")) # it will consider input as float
print(type(val), val)"""

"""name = input("enter  name : ")
age = int(input("enter age : "))
marks = float(input("enter marks : "))
print("Welcome", name, type(name))
print("age =", age , type(age))
print("marks =", marks, type(marks))"""


# practice questions

"""# 1. Write a program to input 2 numbers and print their sum
num1 = int(input("num1 : "))
num2 = int(input("num2 : "))
sum = num1 + num2
print("sum = ", sum)"""

"""# 2. writea program to input side of a square and print its area
side = int(input(" enter square side : "))
area = side ** 2

print("area =", area)"""

"""# 3. Write a program 2 flaoting point numbers and print their average
num1 = float(input("num1 : "))
num2 =  float(input("num2 : "))
avg = (num1 + num2 ) / 2
print('average = ', avg)"""

"""#4. Write a program to input 2 int numbers a and b print True if a is greater than or equal to b, otherwise print False
a = int(input("a : "))
b = int(input("b : "))
result = a >= b
print(result)"""

