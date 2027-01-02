class Solution:
    def longestValidSubarray(self, nums: list[int]) -> int:
        res=0
        unique=set()
        n=len(nums)
        for i in range(n):
            total=0
            unique.clear()
            for j in range(i,n):
                length=j-i+1
                total+=nums[j]
                unique.add(nums[j])
                if total%length==0 and total/length not in unique:
                    res=max(res,length)

        return res
