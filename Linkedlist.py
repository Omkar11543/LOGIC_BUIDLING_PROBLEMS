class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class LinkedList:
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
        new_node.next=self.head
        self.head=new_node
        
    def insert_after_key(self,key,value):
        temp=self.head
        while temp and temp.data!=key:
            temp=temp.next
        if temp:
            new_node=Node(value)
            new_node.next=temp.next
            temp.next=new_node
        else:
            print(f"Key Value {key} is not found.")
            
    def delete_node(self,value):
        if not self.head:
            print("list is empty..!")
            return 
        
        if self.head==value:
            print(f"{value} has been removed")
            self.head=self.head.next
            return 
        
        temp=self.head
        while temp.next and temp.next.data!=value:
            temp=temp.next
        if temp.next:
            print(f"{value} Has been remvoed")
            temp.next=temp.next.next
        else:
            print(f"{value} is not found")
            
    def print_list(self):
        temp=self.head
        while temp:
            print(temp.data,end='->')
            temp=temp.next
        print("None")

li=LinkedList()
li.insert_end(10)
li.insert_end(30)
li.insert_end(40)
li.insert_front(50)
li.insert_after_key(30,20)
li.delete_node(10)
li.insert_end(10)
li.print_list()