from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        prefix_count = {0: 1}

        def dfs(node, current_sum):
            if node is None:
                return 0
            current_sum += node.val
            paths = prefix_count.get(current_sum - targetSum, 0)
            prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1
            paths += dfs(node.left, current_sum)
            paths += dfs(node.right, current_sum)
            prefix_count[current_sum] -= 1   # go back, this node is not on the path any more
            return paths

        return dfs(root, 0)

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
print(solution.pathSum(build_tree([10,5,-3,3,2,None,11,3,-2,None,1]), 8))              # Output: 3
print(solution.pathSum(build_tree([5,4,8,11,None,13,4,7,2,None,None,5,1]), 22))        # Output: 3
