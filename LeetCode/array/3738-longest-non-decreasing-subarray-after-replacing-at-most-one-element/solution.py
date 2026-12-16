class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        prefix=[1]*n
        suffix=[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                prefix[i]=prefix[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                suffix[i]=suffix[i+1]+1
        length=max(max(prefix),max(suffix))
        for i in range(n):
            l=prefix[i-1] if i>0 else 0
            r=suffix[i+1] if i<n-1 else 0
            if i>0 and i<n-1 and nums[i-1]<=nums[i+1]:
                length=max(length,prefix[i-1]+suffix[i+1]+1)
            if i>0:
                length=max(length,prefix[i-1]+1)
            if i<n-1:
                length=max(length,suffix[i+1]+1)
        return length
