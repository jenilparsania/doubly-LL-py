# we will use the two pointers as it is already sorted 
# one pointer- start , other at end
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
    answer = list()
    f_pointer = head
    l_pointer = head
    while l_pointer.next is not None:
        l_pointer = l_pointer.next
    
    while f_pointer and l_pointer and f_pointer.value <l_pointer.value:
        if (f_pointer.value + l_pointer.value)==target:
            answer.append([f_pointer.value,l_pointer.value])
            f_pointer = f_pointer.next
            l_pointer = l_pointer.prev
        
        if (f_pointer.value + l_pointer.value)>target:
            l_pointer = l_pointer.prev
        
        if (f_pointer.value + l_pointer.value)<target:
            f_pointer = f_pointer.next

        if f_pointer==l_pointer:
            break

    return answer
    

array = [2,3,4,5,6,7]
target = 9
dl = DoublyLinkedList()
for number in array:
    dl.append(number)

print(findPairs(dl.head,target))