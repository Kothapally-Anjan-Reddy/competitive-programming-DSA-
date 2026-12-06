from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Step 1: Build graph and calculate degrees
        for u, v in pairs:
            adj[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Step 2: Find starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Step 3: Hierholzer's Algorithm
        path = []

        def dfs(node):
            while adj[node]:
                next_node = adj[node].pop()
                dfs(next_node)

            path.append(node)

        dfs(start)

        # Step 4: Reverse and construct answer
        path.reverse()

        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
