a=list(map(int,input().split()))
r=[]
for i in range(len(a) -1,-1,-1):
    r.append(a[i])
print(*r)