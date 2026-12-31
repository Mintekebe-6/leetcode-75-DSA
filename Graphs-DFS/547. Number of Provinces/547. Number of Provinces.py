from typing import List

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = set()
        provinces = 0
        for start in range(n):
            if start in visited:
                continue
            provinces += 1            # a city we have not seen = a new province
            visited.add(start)
            stack = [start]
            while stack:              # visit every city in this province
                city = stack.pop()
                for other in range(n):
                    if isConnected[city][other] == 1 and other not in visited:
                        visited.add(other)
                        stack.append(other)
        return provinces

solution = Solution()
print(solution.findCircleNum([[1,1,0],[1,1,0],[0,0,1]]))   # Output: 2
print(solution.findCircleNum([[1,0,0],[0,1,0],[0,0,1]]))   # Output: 3
print(solution.findCircleNum([[1,0,0,1],[0,1,1,0],[0,1,1,1],[1,0,1,1]]))   # Output: 1
