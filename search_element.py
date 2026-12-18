arr=list(map(int,input().split()))
target=int(input())
for i in arr:
    if i==target:
        print("ur element is found")
    else:
        print("not found")

