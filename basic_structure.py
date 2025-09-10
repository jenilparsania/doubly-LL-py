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