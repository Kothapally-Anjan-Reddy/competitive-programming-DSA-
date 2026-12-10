class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums={n:i for i,n in enumerate(nums)}

        for key,val in operations:
            i=nums[key]
            del nums[key]
            nums[val]=i
        
        nums=sorted(nums.items(), key= lambda x:x[1])
        return [key for key,val in nums]
