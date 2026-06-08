# def m1():
#     print("Bhavya")
# def calc(a,b):
#     print("Add:", a+b)
#     print("Diff:", a-b)
#     print("Multiply:", a*b)
#     print("Divide:", a/b)
#     print("Floor Div:", a//b)
#     print("Modulus:", a%b)

# c=int(input("enter c value:"))
# d=int(input("Enter d value:"))
# calc(c,d)

# 1. Write a Python function to find the maximum of three numbers.
def max(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c

print(max(21,13,17))

# 2. Write a Python function to sum all the numbers in a list.
def sum_list(list1):
    return sum(list1)
l1=[1,3,2,4,5,6,7]
print(sum_list(l1))
# 3. Write a Python function to multiply all the numbers in a list.
def mul_list(list2):
    result= 1
    for i in list2:
        result=i*result
    return result
l2=[1,3,2,4,5,6,7]
print(mul_list(l2))
# 4. Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    
    return result

print(factorial(5))
# 5. Write a Python program to print the even numbers from a given list.
def even_list(list3):
    evenlist=[]
    for i in list3:
        if i%2==0:
            evenlist.append(i)
        else:
            continue
    return evenlist

l3=[1,3,2,4,5,6,7]
print(even_list(l3))