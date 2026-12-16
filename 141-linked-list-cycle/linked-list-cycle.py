# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):

        if head == None:
            return False
        temp=head
        a=[]
        while temp.next!=None:
            if temp not in a:
                a.append(temp)
                temp=temp.next
            else:
                return True
                break

# class Solution(object):
#     def hasCycle(self, head):
#         slow,fast=head,head
#         while(fast and fast.next):
#             slow=slow.next
#             fast=fast.next.next
#             if slow==fast:        
#                 return True
#         return False