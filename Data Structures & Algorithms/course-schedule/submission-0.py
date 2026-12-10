"""
Input:
-int: # of courses to take
-array of pairs: prereqs: [1] is a prereq of [0]
Output: bool: if possible to finish courses
Plan:
-create directed graph of prereq -> required
-if there is a cycle: false
-hashmap to store: node -> nodes being pointed at
-result array: nodes processed
-array of indegree
-queue: add everything with degree 0
-while queue:
    -process the node:
    -add to result
    -check adj list: anything that is being pointed to:
    -decrement degree by 1
    -add everything with degree 0
"""
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        result = []
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        for prerequisite in prerequisites:
            adj[prerequisite[1]].append(prerequisite[0])
            indegree[prerequisite[0]] += 1

        

        queue = deque()

        for i in range(len(indegree)):
            if indegree[i] == 0:
                queue.append(i)

        while queue:
            curr = queue.popleft()
            result.append(curr)
            for pointed in adj[curr]:
                indegree[pointed] -= 1
                if indegree[pointed] == 0:
                    queue.append(pointed)

        return len(result) == numCourses