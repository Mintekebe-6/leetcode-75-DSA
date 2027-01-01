from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        parent, node = None, root
        while node and node.val != key:
            parent = node
            node = node.left if key < node.val else node.right
        if node is None:
            return root

        if node.left and node.right:
            small_parent, small = node, node.right
            while small.left:
                small_parent, small = small, small.left
            node.val = small.val
            if small_parent is node:
                small_parent.right = small.right
            else:
                small_parent.left = small.right
            return root

        child = node.left if node.left else node.right
        if parent is None:
            return child
        if parent.left is node:
            parent.left = child
        else:
            parent.right = child
        return root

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
print(to_list(solution.deleteNode(build_tree([5,3,6,2,4,None,7]), 3)))
print(to_list(solution.deleteNode(build_tree([5,3,6,2,4,None,7]), 0)))
print(to_list(solution.deleteNode(build_tree([]), 0)))
print(to_list(solution.deleteNode(build_tree([5]), 5)))
