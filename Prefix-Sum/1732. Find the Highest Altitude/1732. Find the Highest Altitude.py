class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitude = 0
        highest = 0
        for g in gain:
            altitude += g
            highest = max(highest, altitude)
        return highest

solution = Solution()
print(solution.largestAltitude([-5,1,5,0,-7]))         # Output: 1
print(solution.largestAltitude([-4,-3,-2,-1,4,3,2]))  # Output: 0
