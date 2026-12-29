class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = {}
        for num in arr:
            count[num] = count.get(num, 0) + 1
        occurrences = list(count.values())
        return len(occurrences) == len(set(occurrences))

solution = Solution()
print(solution.uniqueOccurrences([1,2,2,1,1,3]))               # Output: True
print(solution.uniqueOccurrences([1,2]))                       # Output: False
print(solution.uniqueOccurrences([-3,0,1,-3,1,1,1,-3,10,0]))  # Output: True
