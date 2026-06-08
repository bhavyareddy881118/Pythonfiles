# Exercise 1: Perform Basic Tuple Operations
# Create a Tuple: Create a tuple named my_tuple containing the numbers 1, 2, 3, 4, and 5.
my_tuple=(1,2,3,4,5)
print(my_tuple)
# Access Elements: Access and print the third element of my_tuple.
print(my_tuple[2])
# Tuple Length: Find and print the length of my_tuple.
print(len(my_tuple))
#  Exercise 2: Tuple Repetition
repeat=my_tuple*2
print(repeat)
# Exercise 3: Slicing Tuples
print(my_tuple[2:4:1])
# Exercise 4: Reverse the tuple
print(my_tuple[::-1])
# Exercise 5: Access Nested Tuples
t1=(1,2,3,(4,5),6,7)
print(t1[3][1])
# Exercise 6: Create a tuple with single item 50
t2=(50,)
print(type(t2))
print(t2)
# Exercise 7: Unpack the tuple into 4 variables
t3=(6,7,8,9)
a,b,c,d=t3
print(a)
print(b)
print(c)
print(d)
# Exercise 8: Swap two tuples in Python
t1,t3=t3,t1
print(t1)
print(t3)
# Exercise 9: Copy Specific Elements From Tuple
t = (10, 20, 30, 40, 50)

new_t = (t[1], t[3])   # copy 20 and 40
print(new_t)
# Exercise 10: List to Tuple
lis=[3,4,5]
tup=tuple(lis)
print(tup)