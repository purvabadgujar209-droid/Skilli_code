import threading
import time
def Task1():
    print("start")
    time.sleep(2)
    print("After waiting")
t1=threading.Thread(target=Task1)


def Task2():
    print("start")
    time.sleep(2)
    print("After waiting")
t2=threading.Thread(target=Task2)
t1.start()
t2.start()
t1.join()
t2.join()
print("Main program")