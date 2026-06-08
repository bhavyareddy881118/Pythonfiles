s="bhavya"
reversed=s[::-1]
print(reversed)

#without slicing
ch = "Hello"
rev=""

for i in ch:
    rev = i + rev
print(rev)