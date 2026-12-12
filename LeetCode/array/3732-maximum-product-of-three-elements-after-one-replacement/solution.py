class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1,max2=0,0
        x=(10**5)

        for i in range(len(nums)):
            val=abs(nums[i])
            if abs(val)>max1:
                max2=max1
                max1=val
            elif abs(val)>max2:
                max2=val
        
        return max1*max2*x
