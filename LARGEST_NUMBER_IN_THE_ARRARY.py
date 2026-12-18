a=list(map(int,input().split()))
l=a[0]
for i in a:
    if i>l:
        l=i
print(l)

