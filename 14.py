import time

def fun1():
    print("Start")
    time.sleep(2)
    print("End1")
def fun2():
    print("start2")
    time.sleep(3)
    print("end2")
start_time=time.time()

fun1()
fun2()
end_time=time.time()
print(end_time - start_time,"seconds")