class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        row_count = {}
        for row in grid:
            key = tuple(row)
            row_count[key] = row_count.get(key, 0) + 1
        pairs = 0
        for c in range(n):
            column = tuple(grid[r][c] for r in range(n))
            pairs += row_count.get(column, 0)
        return pairs

solution = Solution()
print(solution.equalPairs([[3,2,1],[1,7,6],[2,7,7]]))                  # Output: 1
print(solution.equalPairs([[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]]))  # Output: 3
