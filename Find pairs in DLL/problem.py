#  run - time error as it is using for loops inside each other , which multiplies upto O(N^2)

"""
Given a sorted doubly linked list of positive distinct elements, the task is to find pairs in a doubly-linked list whose sum is equal to given value target.

 

Example 1:

Input:  
1 <-> 2 <-> 4 <-> 5 <-> 6 <-> 8 <-> 9
target = 7
Output: (1, 6), (2,5)
Explanation: We can see that there are two pairs 
(1, 6) and (2,5) with sum 7.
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

def findPairs(head,target):
    stack = list()
    temp = head
    while temp:
        stack.append(temp.value)
        temp = temp.next
    
    answer =  []
    n = len(stack)
    for i in range(0,n):
        check_number = target - stack[i]
        for j in range(i+1,n):
            if stack[j]==check_number:
                answer.append([stack[i],stack[j]])
    
    
    return answer


array = [2,3,4,5,6,7]
target = 7
dl = DoublyLinkedList()
for number in array:
    dl.append(number)

print(findPairs(dl.head,target))