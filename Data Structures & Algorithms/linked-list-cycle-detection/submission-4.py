# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # visited = []
        # while head:
        #     if head in visited:
        #         return True
        #     else:
        #         visited.append(head)
        #     head = head.next
        # return False


        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        
        return False


        # They will always meet (like a Piste d'athlétisme
        # If a runner is fast than others they will meet in a point