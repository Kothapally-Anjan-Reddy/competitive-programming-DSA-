# cook your dish here
N=int(input())
A=list(map(int,input().split()))
count=0
for i in range(len(A)-1):
    if A[i]%2!=0 and A[i+1]%2==0:
        count+=1
print(count)
