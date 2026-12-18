arr=list(map(int,input().split()))
e=0
o=0
for i in arr:
    if i%2==0:
        e+=1
    else:
        o+=1
print("the number of even values: ",e)
print("the number of odd  values: ",o)
