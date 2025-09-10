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

    def deleteHead(self):
        if self.head is None:
            print("Cannnot delete anything, DLL is empty")
            return
        if self.head.next is None:
            self.head = None
            return
        self.head = self.head.next
        self.head.prev = None
    
    def deleteEnd(self):
        if self.head is None:
            print("Cannnot delete anything, DLL is empty")
            return
        if self.head.next is None:
            self.head = None
            return
        
        temp = self.head

        while temp.next.next is not None:
            temp = temp.next
        temp.next.prev = None
        temp.next = None
        # del temp.next  

    def deleteInbetween(self,index):
        if self.head is None:
            print("cannot delete anything, as DLL is empty")
            return
        if index==0:
            self.deleteHead()
            return
        

        temp = self.head
        counter = 0
        while temp:
            counter+=1
            temp = temp.next
            if counter==index:
                break
        temp.prev.next = temp.next
        temp.next.prev = temp.prev

        

    def insertAt(self,index,value):
        if self.head is None:
            print("LL is empty,cannot create the LL")
        new_node = Node(value)
        
        # edge case : if it we have to add at the beginning 
        if index==0:
            self.head.prev = new_node
            new_node.next = self.head
            self.head = new_node

            
        temp = self.head
        counter = 0
        while temp:
            counter+=1
            if index==counter:
                break
            temp = temp.next
        
        # edge case : if we have to add on the last node 
        if temp.next.next is None:
            self.append(value)
        
        new_node.prev = temp
        new_node.next = temp.next
        temp.next.prev = new_node
        temp.next = new_node

        
  

dl1 = DoublyLinkedList()
dl1.append(1)
dl1.append(2)
dl1.append(3)
dl1.append(4)
dl1.append(5)
dl1.append(10)
dl1.traverse()
dl1.deleteInbetween(1)
dl1.traverse()
print(dl1.insertAt(1,10))
dl1.traverse()

