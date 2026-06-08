s= "Bhargav"

result =""

for i in s:
    if i in result:
        continue
    else:
        result= result+i
print(result)