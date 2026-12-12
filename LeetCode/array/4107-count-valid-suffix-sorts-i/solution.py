class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        n=len(nums)
        prefix=[True]*(n+1) # To know whether the intial things are same or not
        is_desc=True # Tells the suffix after this in decreasing order ot not
        freq=defaultdict(int)
        count=0
        non_zero=0

        def update(x, delta):
            nonlocal non_zero

            if freq[x] == 0:
                non_zero += 1

            freq[x] += delta

            if freq[x] == 0:
                non_zero -= 1

        for i in range(n):
            prefix[i+1]=prefix[i] and nums[i]==target[i]

        
        for i in range(n-1,-1,-1):
            if i<n-1:
                is_desc= is_desc and target[i]>=target[i+1]
            update(nums[i],1)
            update(target[i],-1)
            if non_zero==0 and prefix[i] and is_desc:
                count+=1

        return count
