import threading
def greet():
    print("hello")
t1=threading.Thread(target=greet)

def greet1():
    print("hello 1")
t2=threading.Thread(target=greet1)

def greet2():
    print("hello 2")
t3=threading.Thread(target=greet2)
t1.start()
t2.start()
t3.start()
print("main program")
#by default 1 thread is 
