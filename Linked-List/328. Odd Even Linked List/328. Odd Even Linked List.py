from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        odd = head
        even = head.next
        even_head = even
        while even and even.next:
            odd.next = even.next
            odd = odd.next
            even.next = odd.next
            even = even.next
        odd.next = even_head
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
print(to_list(solution.oddEvenList(build_list([1,2,3,4,5]))))        # Output: [1, 3, 5, 2, 4]
print(to_list(solution.oddEvenList(build_list([2,1,3,5,6,4,7]))))    # Output: [2, 3, 6, 7, 1, 5, 4]
