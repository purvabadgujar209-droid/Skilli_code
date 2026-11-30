import threading
import time
def sq(num):
    print("Square",num*num)
    time.sleep(2)
def cube(num):
        print("\nCube",num*num*num)
        time.sleep(1)
t1=threading.Thread(target=sq,args=(5,))
t2=threading.Thread(target=cube,args=(7,))


t1.start()
t2.start()


t1.join()
t2.join()
print("all inventory done")