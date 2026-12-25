class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preReqMap = {c: [] for c in range(numCourses)}

        for course, prereq in prerequisites:
            preReqMap[course].append(prereq)

        visit = set()
        cycle = set()

        res = []

        def dfs(course):
            if course in cycle:
                return False

            if course in visit:
                return True

            cycle.add(course)

            for prereq in preReqMap[course]:
                if dfs(prereq) == False:
                    return False

            cycle.remove(course)
            visit.add(course)
            res.append(course)
            
            return True

        for c in range(numCourses):
            if dfs(c) == False:
                return []

        return res


            

