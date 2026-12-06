class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        

        needs = [[] for _ in range(numCourses) ]

        for course, prereq in prerequisites:
            needs[course].append(prereq)

        visiting = set()
        finished = set()

        def dfs(course):
            if course in visiting:
                return False
            if course in finished:
                return True

            visiting.add(course)
            for prereq in needs[course]:
                if not dfs(prereq):
                    return False
            
            visiting.remove(course)
            finished.add(course)

            return True

        
        for course in range(numCourses):
            if not dfs(course):
                return False

        return True