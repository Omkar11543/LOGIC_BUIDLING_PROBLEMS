class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
        
    def insert(self,data):
        new_node=Node(data)
        if not self.head:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
    
    def insert_begin(self,data):
        new_node=Node(data)
        if not self.head:
            self.head=new_node
        temp=self.head
        self.head=new_node
        new_node.next=temp
        
    def insert_after_key(self,data,key):
        if not self.head:
            print("Empty")
        new_node=Node(data)
        temp=self.head
        while temp and temp.data!=key:
            temp=temp.next
        if temp:
            new_node.next=temp.next
            temp.next=new_node
        else:
            return f"{key} Value is not Found"
    
    def delete_node(self,value):
        if not self.head:
            print("Empty")
            return
        temp=self.head
        while temp.next and temp.next.data!=value:
            temp=temp.next
        if temp.next:
            temp.next=temp.next.next
        else:
            print("Value is not found")
        
    def search(self,value):
        if not self.head:
            print("Empty")
            return 
        temp=self.head
        count=0
        while temp and temp.data!=value:
            temp=temp.next
            count+=1
        if temp:
            print(f"{value} is found at pos:{count}")
        else:
            print("No value is their")
                    
    def print_list(self):
        if not self.head:
            return
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("None")
li=LinkedList()
li.insert(10)
li.insert(20)
li.insert(30)
li.insert_after_key(15,10)
li.delete_node(20)
li.search(40)
li.print_list()