class Node:
    def __init__(self,value) -> None:
        self.value = value
        self.next = None
        self.prev = None

"""

node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)

node1.next = node2
node2.prev = node1
node2.next = node3
node3.prev = node2
node3.next = node4
node4.prev = node3

print(node1)
print(node1.value)

print(node1.next.next.next.prev.value)
"""



