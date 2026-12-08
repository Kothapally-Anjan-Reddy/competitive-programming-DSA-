class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        total=sum(nums)
        mini=float('inf')
        idx=-1
        sumi=0

        for i in range(n):
            sumi+=nums[i]
            last=(total-sumi)//(n-i-1) if i<n-1 else 0
            res=abs(sumi//(i+1) - last)
            if res<mini:
                mini=res
                idx=i
        return idx
