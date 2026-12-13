class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        preMap = defaultdict(list)

        for crs, pre in prerequisites:
            preMap[crs].append(pre)
            #We have the mappings for every course now, to complete 1 - > we have the requirements
        
        visitedSet = set()
        res = []
        def dfs(crs):
            if crs in visitedSet:
                return False

            if preMap[crs] == []:
                res.append(crs)
                preMap[crs] = []
                return True 

            visitedSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
            visitedSet.remove(crs)
            preMap[crs] = []

            res.append(crs)
            return True 

        for crs in range(numCourses):
            if not dfs(crs):
                return []
        return res

        #right now we have a valid solution to course sched 1
        #we need to implement a way to track the valid traversal and then return it
