from typing import Optional, List
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        view = []
        queue = deque([root])
        while queue:
            level_size = len(queue)        # the queue holds exactly one level now
            for i in range(level_size):
                node = queue.popleft()
                if i == level_size - 1:    # last node of the level = the one we see
                    view.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return view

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
print(solution.rightSideView(build_tree([1,2,3,None,5,None,4])))      # Output: [1, 3, 4]
print(solution.rightSideView(build_tree([1,2,3,4,None,None,None,5]))) # Output: [1, 3, 4, 5]
print(solution.rightSideView(build_tree([1,None,3])))                 # Output: [1, 3]
print(solution.rightSideView(build_tree([])))                         # Output: []
