"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        adj = { None: None }

        curr = head
        while curr:
            copy = Node(curr.val)
            adj[curr] = copy
            curr = curr.next
        
        curr = head
        while curr:
            copy = adj[curr]
            
            copy.next = adj[curr.next]
            copy.random = adj[curr.random]

            curr = curr.next
        
        return adj[head]