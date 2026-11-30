
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinearQueue:
    def __init__(self):
        self.front=None
        self.rear=None

    def enqueue(self,data):
        new_node=Node(data)

        if self.front is None:
            self.front=new_node
            self.rear=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node

    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
        else:
            temp=self.front
            print("Deleted:",temp.data)
            self.front=self.front.next

            if self.front is None:
                self.rear=None

    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return

        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()


q=LinearQueue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()

q.dequeue()
q.display()
