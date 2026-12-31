from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        node = root
        while node and node.val != val:
            if val < node.val:
                node = node.left     # smaller values are on the left
            else:
                node = node.right    # bigger values are on the right
        return node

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

# helper to turn a tree back into the LeetCode list form
def to_list(root):
    values = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue
        values.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values

solution = Solution()
print(to_list(solution.searchBST(build_tree([4,2,7,1,3]), 2)))   # Output: [2, 1, 3]
print(to_list(solution.searchBST(build_tree([4,2,7,1,3]), 5)))   # Output: []
print(to_list(solution.searchBST(build_tree([4,2,7,1,3]), 4)))   # Output: [4, 2, 7, 1, 3]
