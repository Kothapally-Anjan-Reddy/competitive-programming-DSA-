class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        rows,columns=len(grid),len(grid[0])
        visited=set()
        directions=[[0,1],[0,-1],[1,0],[-1,0]]
        q=deque()

        for r in range(rows):
            for c in range(columns):
                if ((r==0 and (grid[r][c] & 1<<0)) or
                    (c==0 and (grid[r][c] & 1<<3)) or
                    (r==rows-1 and (grid[r][c] & 1<<2)) or
                    (c==columns-1 and (grid[r][c] & 1<<1))):
                    visited.add((r,c))
                    q.append((r,c,1))

        while q:
            r,c,steps=q.popleft()
            if r==target[0] and c==target[1]:
                return steps
            for dr,dc in directions:
                if (dr==1 and (grid[r][c] & 1<<2) or
                    dr==-1 and (grid[r][c] & 1<<0) or
                    dc==1 and (grid[r][c] & 1<<1) or
                    dc==-1 and (grid[r][c] & 1<<3)):
                    if r+dr in range(rows) and c+dc in range(columns) and (r+dr,c+dc) not in visited:
                        q.append((r+dr,c+dc,steps+1))
                        visited.add((r+dr,c+dc))                        

        return -1
