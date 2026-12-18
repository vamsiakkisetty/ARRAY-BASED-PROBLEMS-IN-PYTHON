arr=list(map(int,input().split()))
f=-1
s=-1
for i in arr:
    if i>f:
        s=f
        f=i
    elif i>s and i!=f:
        s=i
print(s)