class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows,columns=len(land),len(land[0])
        directions=[[0,1],[0,-1],[1,0],[-1,0]]
        result=[]
        visited=set()

        def bfs(r,c):
            q=deque()
            visited.add((r,c))
            q.append((r,c))
            x,y=r,c

            while q:
                row,col=q.popleft()
                for dr,dc in directions:
                    r,c=row+dr,col+dc
                    if (r in range(rows) and c in range(columns) and (r,c) not in visited and land[r][c]==1):
                        q.append((r,c))
                        visited.add((r,c))
                        x,y=max(x,r),max(y,c)
            return x,y
        

        for r in range(rows):
            for c in range(columns):
                if land[r][c]==1 and (r,c) not in visited:
                    x,y=bfs(r,c)
                    result.append([r,c,x,y])

        return result
