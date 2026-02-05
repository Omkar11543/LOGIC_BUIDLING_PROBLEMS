class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linkedlist:
    def __init__(self):
        self.head=None
        
    def insert_end(self,value):
        new_node=Node(value)
        if not self.head:
            self.head=new_node
            return 
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
      
    def insert_front(self,value):
        new_node=Node(value)
        temp=self.head
        new_node.next=temp
        self.head=new_node
    
    def insert_after_key(self,key,value):
        new_node=Node(value)
        if not self.head:
            print("Empty")
            return 
        temp=self.head
        while temp and temp.data!=key:
            temp=temp.next
        if temp:
            new_node.next=temp.next
            temp.next=new_node
        else:
            print(f"{key} is not found")
    
    def delete_value(self,value):
        if not self.head:
            print("Empty list")
            return 
        if self.head.data==value:
            print(f"{value} is removed")
            self.head=self.head.next
            return 
        temp=self.head
        while temp.next and temp.next.data!=value:
            temp=temp.next
        if temp.next:
            print(f"{value} has been removed")
            temp.next=temp.next.next
        else:
             print(f"{value} is not found")
        
    def search_value(self,value):
        if not self.head:
            print("Empty")
            return 
        temp=self.head
        while temp and temp.data!=value:
            temp=temp.next
        if temp:
            print("True")
        else:
            print("False")
        
    def reverse_list(self):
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
        
l1=Linkedlist()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_front(5)
l1.search_value(30)
l1.print_list()
