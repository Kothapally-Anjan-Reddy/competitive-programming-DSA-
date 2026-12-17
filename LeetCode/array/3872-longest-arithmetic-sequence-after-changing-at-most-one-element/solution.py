
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        prefix = [1]*n
        suffix = [1]*n

        prefix[1] = 2
        suffix[n-2] = 2

        for i in range(2,n):
            if nums[i]-nums[i-1] == nums[i-1]-nums[i-2]:
                prefix[i] = prefix[i-1]+1
            else:
                prefix[i] = 2

        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i] == nums[i+2]-nums[i+1]:
                suffix[i] = suffix[i+1]+1
            else:
                suffix[i] = 2

        res = max(max(prefix),max(suffix))

        for i in range(n):

            if i == 0:
                res = max(res,suffix[i+1]+1)

            elif i == n-1:
                res = max(res,prefix[i-1]+1)

            else:
                res = max(res,prefix[i-1]+1)
                res = max(res,suffix[i+1]+1)

                gap = nums[i+1]-nums[i-1]

                # Difference determined by left side
                if i >= 2:
                    d = nums[i-1]-nums[i-2]

                    if gap == 2*d:
                        right = 1

                        if i+2 < n and nums[i+2]-nums[i+1] == d:
                            right = suffix[i+1]

                        res = max(res,prefix[i-1]+1+right)

                # Difference determined by right side
                if i+2 < n:
                    d = nums[i+2]-nums[i+1]

                    if gap == 2*d:
                        left = 1

                        if i >= 2 and nums[i-1]-nums[i-2] == d:
                            left = prefix[i-1]

                        res = max(res,left+1+suffix[i+1])

        return min(res,n)
