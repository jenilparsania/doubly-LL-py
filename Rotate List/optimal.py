"""
Given the head of a linked list, rotate the list to the right by k places.

 

Example 1:


Input: head = [1,2,3,4,5], k = 2
Output: [4,5,1,2,3]
Example 2:


Input: head = [0,1,2], k = 4
Output: [2,0,1]
"""
class Node:
    def __init__(self,value) -> None:
        self.value = value
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self) -> None:
        self.head=None
    
    def append(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp= temp.next
            temp.next = new_node
            new_node.prev = temp
        
    def traverse(self):
        # edge case
        # if self.head is None 
        if not self.head:
            print("cannot traverse, DLL is empty")
            return
        temp = self.head

        while temp:
            print(temp.value,end=" ")
            temp = temp.next
        print()





def rotateRight(head, k):
        """
        :type head: ListNode
        :type k: int
        :rtype: ListNode
        """

        if head is None or head.next is None:
            return head

        length = 0
        temp = head
        while temp:
            length +=1
            end = temp
            temp= temp.next
        
        temp = head
        k = k % length
        rotations = length - k

        if rotations==0:
            return head

        end.next = head
        # now it is circular
        
        for i in range(0,rotations):
            prev = temp
            temp = temp.next

        head = prev.next
        prev.next = None

        

        return head

