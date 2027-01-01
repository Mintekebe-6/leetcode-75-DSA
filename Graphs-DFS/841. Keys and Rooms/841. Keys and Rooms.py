from typing import List

class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        visited = {0}
        stack = [0]
        while stack:
            room = stack.pop()
            for key in rooms[room]:
                if key not in visited:
                    visited.add(key)
                    stack.append(key)
        return len(visited) == len(rooms)

solution = Solution()
print(solution.canVisitAllRooms([[1],[2],[3],[]]))
print(solution.canVisitAllRooms([[1,3],[3,0,1],[2],[0]]))
print(solution.canVisitAllRooms([[]]))
