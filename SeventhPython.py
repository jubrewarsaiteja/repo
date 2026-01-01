#functions
"""def sum(a,b):
    sum = a + b
    print(sum)
    return sum
sum(2,3)#function calling
sum(10,5)
sum(5,8)

def calc_sum(a,b):#function defination
    return a + b
sum = calc_sum(178,179)
print(sum)"""

"""def print_hello():
    print("hello")
output = print_hello()
print(output)"""#returns None

#average of 3 numbers
"""def avg(a,b,c):
    sum = a+b+c
    avg = sum/3
    print(avg)
    return avg
avg(1,2,3)"""

"""def calc_prod(a,b=1):
    print(a*b)
    return a*b
calc_prod(6)"""

#lets practice
#1.write a program to print length of a list(list is the parameter).
"""nums = [2,4,5,6,7,8]

def print_len(list):
    print(print_len(nums))"""

#2.Write a program to print the elements of a list in a single line.(list is the parameter)









#recursion
#printing n to 1 backwards.
"""def show(n):
    if(n==-1):
        return
    print(n)
    show(n-1)
    print("END")
show(5)"""#prints 5,4,3,2,1,0

#printing factorial of n.
"""def fact(n):
    if(n == 0 or n == 1):
        return 1
    else:
         return fact(n - 1) * n
print(fact(5))"""

#printing sum of first 'n' natural numbers.
"""def calc_sum(n):
    if(n == 0):
        return 0
    return calc_sum(n-1) + n
sum = calc_sum(5)
print(sum)"""

def print_list(list,idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

fruits = ["Mango","Banana","Grapes"]
print_list(fruits)    






