class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    
    def insert_end(self,value):
        new_node=Node(value)
        if  not self.head:
            self.head=new_node
            return 
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
    
    def reverse(self):
        curr=self.head
        prev=None
        while curr:
            next=curr.next
            curr.next=prev
            prev=curr
            curr=next
        self.head=prev
    
    def print_list(self):
        temp=self.head
        while temp:
            print(temp.data,end='->')
            temp=temp.next
        print("None")
        
l1=LinkedList()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_end(30)
l1.reverse()
l1.print_list()
