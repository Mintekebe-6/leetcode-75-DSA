class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)
        only1 = list(set1 - set2)
        only2 = list(set2 - set1)
        return [only1, only2]

solution = Solution()
print(solution.findDifference([1,2,3], [2,4,6]))      # Output: [[1, 3], [4, 6]]
print(solution.findDifference([1,2,3,3], [1,1,2,2]))  # Output: [[3], []]
