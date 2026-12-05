class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        if sum(nums)==k:return []
        prefix=[]
        n=len(nums)
        total=0
        for num in nums:
            total+=num
            prefix.append(total)

        for i in range(n):
            if prefix[i]==k:
                for j in range(i+1,n):
                    if nums[j]!=nums[i]:
                        nums[i],nums[j]=nums[j],nums[i]
                        return nums
                for j in range(i):
                    if nums[j]!=nums[i+1]:
                        nums[i+1],nums[j]=nums[j],nums[i+1]
                        return nums
                return []

        return nums
