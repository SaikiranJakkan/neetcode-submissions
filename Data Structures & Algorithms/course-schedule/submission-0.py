class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preReqMap = { i : [] for i in range(numCourses)}

        visit = set()

        for course, prereq in prerequisites:
            preReqMap[course].append(prereq)

        def dfs(course):
            if course in visit:
                return False
            
            if preReqMap[course] == []:
                return True

            visit.add(course)

            for prereq in preReqMap[course]:
                if not dfs(prereq):
                    return False

            visit.remove(course)

            preReqMap[course] = []

            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True



            