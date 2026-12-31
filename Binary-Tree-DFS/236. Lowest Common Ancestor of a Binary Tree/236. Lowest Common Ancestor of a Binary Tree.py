from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        parent = {root: None}
        stack = [root]
        while p not in parent or q not in parent:   # walk down until p and q both have a parent
            node = stack.pop()
            for child in (node.left, node.right):
                if child:
                    parent[child] = node
                    stack.append(child)

        ancestors = set()
        while p:                # every node from p up to the root
            ancestors.add(p)
            p = parent[p]
        while q not in ancestors:   # go up from q until we meet one of them
            q = parent[q]
        return q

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

def find(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val == val:
            return node
        for child in (node.left, node.right):
            if child:
                stack.append(child)

solution = Solution()
root = build_tree([3,5,1,6,2,0,8,None,None,7,4])
print(solution.lowestCommonAncestor(root, find(root, 5), find(root, 1)).val)   # Output: 3
print(solution.lowestCommonAncestor(root, find(root, 5), find(root, 4)).val)   # Output: 5
root = build_tree([1,2])
print(solution.lowestCommonAncestor(root, find(root, 1), find(root, 2)).val)   # Output: 1
