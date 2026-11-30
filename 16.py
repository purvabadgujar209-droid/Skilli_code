import threading
import time
def ver_order():
    print("started")
    time.sleep(2)
    print("successfully")
def payment():
    print("started")
    time.sleep(3)
    print("success")
def update():
    print("started")
    time.sleep(3)
    print("success")
    
t1=threading.Thread(target=ver_order)
t2=threading.Thread(target=payment)
t3=threading.Thread(target=update)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
print("all inventory done")