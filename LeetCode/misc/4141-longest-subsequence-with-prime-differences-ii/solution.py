class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        limit=max(nums)-min(nums)+1
        is_prime= bytearray([1])* limit
        is_prime[0]=0
        if len(is_prime)>1:
            is_prime[1]=0
        
        for i in range(2,int(limit**0.5)+1):
            if is_prime[i]:
                for j in range(i*i,limit,i):
                    is_prime[j]=0

        dp=[1]*len(nums)

        for i in range(1,len(nums)):
            for j in range(i):
                if is_prime[abs(nums[i]-nums[j])]:
                    dp[i]=max(dp[i],dp[j]+1)

        return max(dp)
