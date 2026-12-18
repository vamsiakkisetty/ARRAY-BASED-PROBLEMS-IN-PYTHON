arr=list(map(int,input().split()))
f=int(input())
c=False
for i in arr:
    if f<=i:
        c=True
    break
if c:
    print("yes")
else:
    print("No")
