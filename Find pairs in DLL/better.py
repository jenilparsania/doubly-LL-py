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
    my_set = set()
    temp = head
    result = []
    while temp:
        if target-temp.value in my_set:
            result.append([target-temp.value,temp.value])
        my_set.add(temp.value)
        temp = temp.next
    return result
    

array = [2,3,4,5,6,7]
target = 9
dl = DoublyLinkedList()
for number in array:
    dl.append(number)

print(findPairs(dl.head,target))