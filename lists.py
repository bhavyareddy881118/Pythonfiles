# a=[12,12,12.5,"Uncodemy",True]

# print(a[0:4])

# print(a[::-1])


# b = [12,12,12.5,"Uncodemy",True]

# print(b[2])
# print(len(b))

# c = []
# if len(c)==0:
#     print("list is empty")
# else:
#     print("list is not empty")


#List manipulation 
#change element

# b = [12,12,12.5,"Uncodemy",True]

# b[2]=200  #assigning
# print(b)
# b.append(600) # appending
# print(b)
# b.insert(2,300)  #inserting
# print(b)

# b.remove(600) #remove
# print(b)

# b.pop(0)
# print(b)  #remove index


# Exercise 3: Sum and average of all numbers in a list

b=[12,12,12.5]
print(sum(b))

# Exercise 4: Reverse a list
b=[12,12,12.5]
print(b[::-1])
b.reverse()
print(b)
# Exercise 5: Turn every item of a list into its squar
lst = [1, 2, 3, 4]

squares = [x**2 for x in lst]
print(squares)
# Exercise 6: Find Maximum and Minimum
lst = [1, 2, 3, 4]
print(max(lst))
print(min(lst))

# Exercise 7: Count Occurrences
lst = [4,2,3,4]
for i in lst:
    print(lst.count(i))
# Exercise 8: Sort a list of numbers
lst = [4,2,6,1,9]
lst.sort()
print(lst)
# Exercise 9: Create a copy of a list

c= lst.copy()
print(c)
# Exercise 10: Combine two lists

d= lst + c
print(d)

