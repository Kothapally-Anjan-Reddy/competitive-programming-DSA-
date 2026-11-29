class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        def reverse(num):
            res=0
            while num>0:
                rem=num%10
                res=res*10+rem
                num=num//10
            return res
        
        seen=set(nums)
        for num in nums:
            if reverse(num) not in seen:
                return num
        return -1
