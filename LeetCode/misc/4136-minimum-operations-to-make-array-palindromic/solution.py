class Solution:
    def minOperations(self, nums: list[int]) -> int:
        ids = {x: i for i, x in enumerate(set(nums))}

        k = len(ids)
        parent = list(range(k))
        size = [1] * k

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        steps = 0
        l, r = 0, len(nums) - 1

        while l < r:
            a = find(ids[nums[l]])
            b = find(ids[nums[r]])

            if a != b:
                if size[a] < size[b]:
                    a, b = b, a

                parent[b] = a
                size[a] += size[b]
                steps += 1

            l += 1
            r -= 1

        return steps
