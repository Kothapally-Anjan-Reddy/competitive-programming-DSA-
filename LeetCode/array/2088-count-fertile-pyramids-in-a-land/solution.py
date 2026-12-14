class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(grid):
            m, n = len(grid), len(grid[0])
            dp = [[0] * n for _ in range(m)]
            ans = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if grid[r][c] == 0:
                        continue

                    dp[r][c] = 1

                    if r + 1 < m and 0 < c < n - 1:
                        dp[r][c] += min(
                            dp[r+1][c-1],
                            dp[r+1][c],
                            dp[r+1][c+1]
                        )

                    ans += dp[r][c] - 1

            return ans

        normal = count(grid)
        inverse = count(grid[::-1])

        return normal + inverse
