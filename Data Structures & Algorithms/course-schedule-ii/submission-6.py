class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = defaultdict(list)
        res = []
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visited = set()
        completedSet = set()

        def dfs(crs):
            if crs in visited:
                return False
            if crs in completedSet:
                return True 
            
            visited.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            
            
            completedSet.add(crs)
            visited.remove(crs)
            res.append(crs)
            return True 
            
        for i in range(numCourses):
            if not dfs(i):
                return []
            
        return res

        
        