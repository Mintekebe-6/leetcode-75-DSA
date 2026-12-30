from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def get_leaves(node, leaves):
            if node is None:
                return
            if node.left is None and node.right is None:
                leaves.append(node.val)
                return
            get_leaves(node.left, leaves)
            get_leaves(node.right, leaves)

        leaves1 = []
        leaves2 = []
        get_leaves(root1, leaves1)
        get_leaves(root2, leaves2)
        return leaves1 == leaves2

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
tree1 = build_tree([3,5,1,6,2,9,8,None,None,7,4])
tree2 = build_tree([3,5,1,6,7,4,2,None,None,None,None,None,None,9,8])
print(solution.leafSimilar(tree1, tree2))                                # Output: True
print(solution.leafSimilar(build_tree([1,2,3]), build_tree([1,3,2])))    # Output: False
