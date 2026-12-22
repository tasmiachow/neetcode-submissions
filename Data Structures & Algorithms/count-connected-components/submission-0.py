from collections import defaultdict
from collections import deque
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        adjList = defaultdict(list)
        for n1, n2 in edges: 
            adjList[n1].append(n2)
            adjList[n2].append(n1)
        
        count = 0 
        queue = deque([])
        visit = set()

        def bfs(queue, visit):
            while queue:
                node = queue.popleft()
                for neigh in adjList[node]:
                    if neigh not in visit:
                        queue.append(neigh)
                        visit.add(neigh)
        for i in range(n):
            if i not in visit:
                queue.append(i)
                visit.add(i) 
                bfs(queue, visit)
                count+=1
        return count

        
            