class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for course, prereq in prerequisites:
            adj[course].append(prereq)
        
        visited = set()

        def dfs(curr):
            if adj[curr] == []:
                return True
            if curr in visited:
                return False
            
            visited.add(curr)

            for prereq in adj[curr]:
                if not dfs(prereq):
                    return False
            
            visited.remove(curr)

            adj[curr] = []

            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True