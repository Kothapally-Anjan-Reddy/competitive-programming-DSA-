class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        t=-5

        while True:
            t+=5
            left=0
            if numAdults-4>=0:
                numAdults-=4
            else:
                left=abs(numAdults-4)
                numAdults=0
            if numChildren-8-left<0:
                return t
            numChildren-=8+left
