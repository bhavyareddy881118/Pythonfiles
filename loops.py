# for i in range(5,11):
#     print(i,end=" ")

a=0

# while a<=25:
#     print(a, end=" ")
#     a+=1


# for i in range(1,26):
#     print(i,end=" ")


# for i in range(-25,-4):
#     print(i,end=" ")


a = 1
while a <=10:
    print(a,end=" ")
    a+=1


n= int(input("Enter number:"))

sum=0

for i in range(1,n+1):
    sum+=i
print(sum)


m= int(input("Enter number:"))

for i in range(1,11):
    print(i*m)




t= int(input("Enter number:"))
count=0
if t==0:
    count=1
else:
    while t!=0:
        t=t//10
        count+=1
print(count)


