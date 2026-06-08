s= input("Enter:")

# r = s[::-1]

# if s==r:
#     print("palindrome")
# else:
#     print("no")


rev = ""
for i in s:
    rev=i+rev
if s==rev:
    print("palindrome")
else:
    print("no")
