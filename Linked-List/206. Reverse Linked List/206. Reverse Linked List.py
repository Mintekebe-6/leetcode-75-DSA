from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        return prev

# helpers to test the code outside LeetCode
def build_list(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next

def to_list(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values

solution = Solution()
print(to_list(solution.reverseList(build_list([1,2,3,4,5]))))  # Output: [5, 4, 3, 2, 1]
print(to_list(solution.reverseList(build_list([1,2]))))        # Output: [2, 1]
print(to_list(solution.reverseList(build_list([]))))           # Output: []
