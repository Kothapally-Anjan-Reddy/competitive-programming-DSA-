class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        n=len(piles)
        dp={} #This contains cache which tells what max score we can get in a certain remaining piles for Alice

        def dfs(l,r):
            if l>r:
                return 0
            
            if (l,r) in dp:
                return dp[(l,r)]
            
            even=True if (r-l)%2 else False

            left=piles[l] if even else 0
            right=piles[r] if even else 0

            dp[(l,r)]= max(dfs(l+1,r)+left, dfs(l,r-1)+right)

            return dp[(l,r)]
        
        return dfs(0,n-1) > (sum(piles) //2)
