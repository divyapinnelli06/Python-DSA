class Node:
    def __init__(self,data):
        
        self.data=data
        self.next=None


Node1 = Node(10)
Node2 = Node(20)
Node3 = Node(30)
Node4 = Node(90)
Node1.data=30
Node1.next=Node2
Node3.next=Node4
print(Node1.data)
print(Node1.next.data)
print(Node3.data)
print(Node3.next.data)