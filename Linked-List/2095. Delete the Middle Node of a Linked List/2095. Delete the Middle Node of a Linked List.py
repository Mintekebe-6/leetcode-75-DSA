from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head.next is None:
            return None
        slow = head
        fast = head.next.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        slow.next = slow.next.next
        return head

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
print(to_list(solution.deleteMiddle(build_list([1,3,4,7,1,2,6]))))  # Output: [1, 3, 4, 1, 2, 6]
print(to_list(solution.deleteMiddle(build_list([1,2,3,4]))))        # Output: [1, 2, 4]
print(to_list(solution.deleteMiddle(build_list([2,1]))))            # Output: [2]
