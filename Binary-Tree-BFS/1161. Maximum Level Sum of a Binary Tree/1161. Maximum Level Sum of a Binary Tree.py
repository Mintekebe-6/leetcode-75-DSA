from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        best_sum = float('-inf')
        best_level = 1
        level = 0
        queue = deque([root])
        while queue:
            level += 1
            level_sum = 0
            for _ in range(len(queue)):
                node = queue.popleft()
                level_sum += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if level_sum > best_sum:      # only bigger, so a tie keeps the smaller level
                best_sum = level_sum
                best_level = level
        return best_level

# helper to build a tree from the LeetCode list form, None means no node
def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

solution = Solution()
print(solution.maxLevelSum(build_tree([1,7,0,7,-8,None,None])))                          # Output: 2
print(solution.maxLevelSum(build_tree([989,None,10250,98693,-89388,None,None,None,-32127])))   # Output: 2
print(solution.maxLevelSum(build_tree([-1,-2,-3])))                                     # Output: 1
