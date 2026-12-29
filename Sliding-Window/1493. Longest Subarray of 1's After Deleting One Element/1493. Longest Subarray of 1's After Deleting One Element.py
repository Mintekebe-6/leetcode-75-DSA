class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zeros = 0
        longest = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            longest = max(longest, right - left)
        return longest

solution = Solution()
print(solution.longestSubarray([1,1,0,1]))            # Output: 3
print(solution.longestSubarray([0,1,1,1,0,1,1,0,1]))  # Output: 5
print(solution.longestSubarray([1,1,1]))              # Output: 2
