list1=[]
for i in range(1,100001):
    list1.append(i)
target=99
list2=list(range(1,100000))
for i in list2:
    if i==target:
        seen=True
        break
        print("found")
    else:
        print("not found")