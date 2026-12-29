class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        position = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1

solution = Solution()
nums = [0,1,0,3,12]
solution.moveZeroes(nums)
print(nums)  # Output: [1, 3, 12, 0, 0]
nums = [0]
solution.moveZeroes(nums)
print(nums)  # Output: [0]
