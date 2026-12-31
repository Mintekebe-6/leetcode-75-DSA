from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        best = 0
        # (node, length of the zigzag that ends here, True if we came here by going left)
        stack = [(root.left, 1, True), (root.right, 1, False)]
        while stack:
            node, length, went_left = stack.pop()
            if node is None:
                continue
            best = max(best, length)
            if went_left:
                stack.append((node.right, length + 1, False))   # turn, the zigzag goes on
                stack.append((node.left, 1, True))              # same way, start a new zigzag
            else:
                stack.append((node.left, length + 1, True))
                stack.append((node.right, 1, False))
        return best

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
print(solution.longestZigZag(build_tree([1,None,1,1,1,None,None,1,1,None,1,None,None,None,1])))   # Output: 3
print(solution.longestZigZag(build_tree([1,1,1,None,1,None,None,1,1,None,1])))                    # Output: 4
print(solution.longestZigZag(build_tree([1])))                                                    # Output: 0
