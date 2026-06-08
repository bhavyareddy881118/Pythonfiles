# Exercise 1: Perform Basic Set Operations
s={"apple", "banana", "mango","orange"}
print(s)
# Exercise 2: Union of Sets
s1={1,2,3,4,5,6}
s2={3,4,5,6,7,8}
print("union:",s1|s2)
# Exercise 3: Intersection of Sets
print("Intersection:",s1&s2)
# Exercise 4: Difference of Sets
print("Difference:",s1-s2)
# Exercise 5: Symmetric Difference
print("Symmetric difference:",s1^s2)
# Exercise 6: Add a list of Elements to a Set
s.add(9)
print(s)
# Exercise 8: Remove Items From Set Simultaneously
s.remove("orange")
print(s)
# Exercise 9: Check Subset
A = {1, 2}
B = {1, 2, 3, 4}
print(A.issubset(B))
# Exercise 10: Check Superset
A = {1, 2, 3, 4}
B = {1, 2}

print(A.issuperset(B)) 