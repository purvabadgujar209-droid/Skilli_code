import threading
def greet(name,age):
    print("hello",name)
    print("this is age",age)
t1=threading.Thread(target=greet,args=("Purva",21))
t1.start()
t1.join()