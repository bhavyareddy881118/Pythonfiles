s= "aabbcddee"

# for ch in s:
#     if s.count(ch)==1:
#         print(ch)
#         break

# without using count

for ch in s:
    freq=0

    for x in s:
        if ch==x:
            freq=freq+1
    if freq==1:
        print(ch)
        break