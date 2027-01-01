from typing import List

class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        changes = 0
        visited = {0}
        stack = [0]
        while stack:
            city = stack.pop()
            for nxt, cost in graph[city]:
                if nxt not in visited:
                    changes += cost
                    visited.add(nxt)
                    stack.append(nxt)
        return changes

solution = Solution()
print(solution.minReorder(6, [[0,1],[1,3],[2,3],[4,0],[4,5]]))
print(solution.minReorder(5, [[1,0],[1,2],[3,2],[3,4]]))
print(solution.minReorder(3, [[1,0],[2,0]]))
