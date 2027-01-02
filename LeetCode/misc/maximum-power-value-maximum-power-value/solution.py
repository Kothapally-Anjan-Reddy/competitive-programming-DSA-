class Solution:
    def maximumPowerValue(self, n: int) -> int:
        if n<3:return 1
        x,y=1,n
        while x<y:
            mid1=(x+y)//2
            mid2=mid1+1
            res1=(n-mid1)*log(mid1)
            res2=(n-mid2)*log(mid2)
            if res1>res2:
                y=mid1
            else:
                x=mid2

        return pow(x,n-x,(10**9)+7)
