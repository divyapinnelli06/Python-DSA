l1=[4,5,3,7,6]
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def createlist(l1):
    head=None
    temp=head
    for i in l1:
        newNode=Node(i)
        if head is None:
            head=newNode
            temp=head
            
        if temp.next:
            temp=temp.next
            temp.next=newNode
        

createlist(l1)
    
