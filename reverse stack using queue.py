class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def isEmpty(self):
        return self.front is None

    def enqueue(self, element):
        new_node = Node(element)

        if self.rear is None:
            self.rear = self.front = new_node
            return
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.isEmpty():
            print("Queue is empty")

        else:
            temp = self.front

            # 🔴 CHANGE 1: Store and return deleted data
            data = temp.data
            self.front = self.front.next

            # 🔴 CHANGE 2: Reset rear if queue becomes empty
            if self.front is None:
                self.rear = None

            return data


class Stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        return self.top is None

    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.isEmpty():
            print("Stack is empty")

        else:
            temp = self.top

            # 🔴 CHANGE 3: Return deleted data instead of printing
            data = temp.data
            self.top = self.top.next
            return data

    # 🔴 CHANGE 4: NEW REVERSE METHOD
    def reverse(self, q):

        while not self.isEmpty():
            q.enqueue(self.pop())

        while not q.isEmpty():
            self.push(Node(q.dequeue()))

    def display(self):
        temp = self.top
        print("Stack:")

        while temp:
            print(temp.data)
            temp = temp.next


st = Stack()
q = Queue()

st.push(Node(10))
st.push(Node(20))
st.push(Node(30))
st.push(Node(40))

print("Before reversing:")
st.display()

# 🔴 CHANGE 5: Calling reverse method
st.reverse(q)

print("After reversing:")
st.display()