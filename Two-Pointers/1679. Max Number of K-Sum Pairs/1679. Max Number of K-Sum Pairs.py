class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        nums.sort()
        left = 0
        right = len(nums) - 1
        operations = 0
        while left < right:
            total = nums[left] + nums[right]
            if total == k:
                operations += 1
                left += 1
                right -= 1
            elif total < k:
                left += 1
            else:
                right -= 1
        return operations

solution = Solution()
print(solution.maxOperations([1,2,3,4], 5))    # Output: 2
print(solution.maxOperations([3,1,3,4,3], 6))  # Output: 1
