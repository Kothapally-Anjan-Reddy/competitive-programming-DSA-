class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        score=0
        unique={}
        for num in nums:
            while num>0:
                x=num%10
                unique[x]=unique.get(x,0)+1
                num//=10
            for key,val in unique.items():
                if val>1:
                    score+=key*val
            unique.clear()

        return score
