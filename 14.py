import time
import threading
def fun1():
    print("Start")
    time.sleep(2)
    print("End1")
def fun2():
    print("start2")
    time.sleep(3)
    print("end2")
    
def display(name,roll):
   print(name,roll)
    
start_time=time.time()
t1=threading.Thread(target=fun1)
t2=threading.Thread(target=fun2)
t3=threading.Thread(target=display,args=("Tina",1))
t4=threading.Thread(target=display,args=("Tina",1))
t5=threading.Thread(target=display,args=("Tina",1))
t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
t1.join()
t2.join()
t3.join()
t4.join()
t5.join()
end_time=time.time()
print(end_time - start_time,"seconds")