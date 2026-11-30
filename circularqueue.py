
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class CircularQueue:
    def __init__(self):
        self.front=None
        self.rear=None

    def enqueue(self,data):
        new_node=Node(data)

        if self.front is None:
            self.front=new_node
            self.rear=new_node
            self.rear.next=self.front
        else:
            self.rear.next=new_node
            self.rear=new_node
            self.rear.next=self.front

    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")

        elif self.front == self.rear:
            print("Deleted:",self.front.data)
            self.front=None
            self.rear=None

        else:
            temp=self.front
            print("Deleted:",temp.data)
            self.front=self.front.next
            self.rear.next=self.front

    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return

        temp=self.front

        while True:
            print(temp.data,end=" ")
            temp=temp.next

            if temp == self.front:
                break
        print()


q=CircularQueue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()

q.dequeue()
q.display()
