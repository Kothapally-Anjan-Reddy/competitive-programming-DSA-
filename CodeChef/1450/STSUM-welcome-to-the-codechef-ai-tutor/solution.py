# cook your dish here
N=int(input())
adj=[[] for _ in range(N+1)]

for _ in range(N-1):
    a,b=map(int,input().split())
    adj[a].append(b)
    adj[b].append(a)

parent=[0]*(N+1)
order=[1]

for u in order:
    for v in adj[u]:
        if v!=parent[u]:
            parent[v]=u
            order.append(v)
res=list(range(N+1))

for u in reversed(order[1:]):
    res[parent[u]]+=res[u]

print(*res[1:])
