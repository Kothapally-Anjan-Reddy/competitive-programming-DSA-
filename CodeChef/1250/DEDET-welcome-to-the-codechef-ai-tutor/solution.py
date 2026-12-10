# cook your dish here
T=int(input())
for _ in range(T):
    n,sx,sy,ex,ey,bx,by=map(int,input().split())
    ans=abs(sx-ex)+abs(sy-ey)
    if ( sx==ex and ex==bx and by>min(sy,ey) and by<max(sy,ey) ) or ( sy==ey and ey==by and bx>min(sx,ex) and bx<max(sx,ex)):
        ans+=2
    print(ans)
