class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for course, prereq in prerequisites:
            adj[course].append(prereq)
        
        visit = set()

        def dfs(course):
            if adj[course] == []:
                return True
            if course in visit:
                return False
            
            visit.add(course)

            for prereq in adj[course]:
                if not dfs(prereq):
                    return False
            
            visit.remove(course)

            adj[course] = []
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True