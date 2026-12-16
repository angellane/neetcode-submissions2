class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        connections = [[] for _ in range(n)]
        for u, v in edges:
            connections[u].append(v)
            connections[v].append(u)
        visit = set()


        def dfs(curr, prev):
            if curr in visit:
                return False
            visit.add(curr)

            for nei in connections[curr]:
                if nei == prev:
                    continue
                if not dfs(nei, curr):
                    return False
            return True

        return dfs(0, -1) and len(visit) == n
            



        