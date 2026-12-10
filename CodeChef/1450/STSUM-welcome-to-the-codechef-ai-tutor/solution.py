# cook your dish here
N=int(input())
res=[]
for i in range(1,N+1):
    res.append(i)

A=[]

for _ in range(N-1):
    a,b=map(int,input().split())
    A.append([a,b])

A.sort(reverse=True)

for a,b in A:
    res[a-1]+=res[b-1]

for num in res[:-1]:
    print(num,end=" ")
print(res[-1])
