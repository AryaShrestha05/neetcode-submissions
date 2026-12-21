class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preReq = { c:[] for c in range(numCourses)}
        for crs, pre in prerequisites:
            preReq[crs].append(pre)

        output = []
        visit = set()
        cycle = set()

        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visit:
                return True
            
            cycle.add(crs)
            for pre in preReq[crs]:
                if not dfs(pre): return False
            cycle.remove(crs)
            visit.add(crs)
            output.append(crs)
            return True
        
        for course in range(numCourses):
            if not dfs(course): return []
        return output
