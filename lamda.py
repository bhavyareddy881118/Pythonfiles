#Write a Python program to sort tuples using Lambda.
lis1 = [3, 7, 2, 1, 8]

sorted_list = sorted(lis1, key=lambda x: -x)

print(sorted_list)

#Write a Python program to square and cube every number in a given list of integers using Lambda
numbers = [1, 2, 3, 4, 5]

square = list(map(lambda x: x**2, numbers))
cube = list(map(lambda x: x**3, numbers))

print("Square:", square)
print("Cube:", cube)

#Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_count = len(list(filter(lambda x: x % 2 == 0, numbers)))
odd_count = len(list(filter(lambda x: x % 2 != 0, numbers)))

print("Even count:", even_count)
print("Odd count:", odd_count)
#Write a Python program to add two given lists using map and lambda.
list1 = [1, 2, 3]
list2 = [4, 5, 6]

result = list(map(lambda x, y: x + y, list1, list2))

print(result)