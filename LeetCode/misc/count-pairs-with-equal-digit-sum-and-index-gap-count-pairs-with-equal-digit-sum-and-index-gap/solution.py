class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        freq={}
        pairs=0
        def digit_sum(num):
            res=0
            while num>0:
                res+=num%10
                num=num//10
            return res

        for i in range(d,len(nums)):
            total=digit_sum(nums[i-d])
            freq[total]=freq.get(total,0)+1
            val=freq.get(digit_sum(nums[i]),0)
            pairs+=val

        return pairs
