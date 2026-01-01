#prints Sai 5 times
"""count = 1
while count <= 5 :
    print("Sai")
    count += 1"""

#prints Teja 10 times   
"""i = 1
while i <= 10 :
    print("Teja")
    i += 1"""
    
#prints numbers from 1 to 5
"""j = 1
while j <= 5 :
   print(j)
   j += 1
print("Loop Ended")"""

#prints numbers from 5 to 1
"""i = 5
while i >= 1 :
    print(i)
    i -= 1
print("Loop Ended")"""

#lets practice
#print numbers from 1 to 100.
"""i = 1
while i <= 100 :
    print(i)
    i += 1"""

#print numbers from 100 to 1.
"""i = 100
while i >= 1 :
    print(i)
    i -= 1"""

#print the multiplication table of a number.
"""n = int(input("enter number : "))
i = 1
while i <= 10 :
    print(n*i)
    i += 1 """
#print the elements of the following list using a loop.
#[1,4,9,16,25,36,49,64,81,100]
"""nums = [1,4,9,16,25,36,49,64,81,100]
idx = 0
while idx < len(nums):
    print(nums[idx])
    idx += 1""" 

#Search for a number 'x' in this tuple using loop.
"""nums = (1,4,9,16,25,36,49,64,81,100)
x = 36
i = 0
while i <= len(nums) :
    if(nums[i] == x):
        print("Found at idx", i)
    else:
        print("finding...")  
    i += 1 """

#Break and continue 
"""i = 1
while i <= 5:
   print(i)
   if(i == 3):

        break
   i += 1
print("end of loop")"""


"""i = 0
while i <= 5:
   if(i == 3):
      i += 1
      continue   # skip
   print(i)
   i += 1"""


#printing odd numbers
"""i = 1
while i <= 10:
   if(i % 2 == 0):
      i += 1
      continue   # skip
   print(i)
   i += 1
#printing even numbers
i = 0
while i <= 10:
   if(i % 2 != 0):
      i += 1
      continue   # skip
   print(i)
   i += 1"""
# for loop
"""list = [1,2,3,4,5]
for val in list:
    print(val)"""

#for each loop
"""str = "apnacollege"
for char in str :
    if(char == 'o'):
        print("o found")
        break
    print(char)
else:
    print("END")"""

#lets practice
# #print the elements of following list using a loop.
"""list = [1,2,3,4,5,6,7,89,]
for el in list:
    print(el)


#Search for a number 'x' in this tuple using loop.    
list = (1,2,3,4,5,6,7,89,)
x = 6

idx = 0
for el in list:
    if(el == x):
        print("number  found at idx", idx)
    idx += 1"""

#range function
#print(range(5))# prints from 0 to 4

#seq = range(10)
"""for i in range(10):#prints from 0 to 9, range(stop)
    print(i)"""

"""for i in range(2, 10):#prints from 2 to 9, range(start,stop)
   print(i)"""

"""for i in range(2,100,2):#prints like 2,4,6,8, range(start,stop,step)
    print(i)"""

#lets practice 
#print numbers from 1 to 100.
"""for i in range(1,101):
    print(i)"""

#print numbers from 100 to 1.
"""for i in range(100,0,-1):
    print(i)"""

#print the multiplication table of number n
"""n = int(input("enter number : "))
for i in range(1,11):
    print(n * i)"""

#pass statement
for i in range(10):
    pass
print("some useful work")

