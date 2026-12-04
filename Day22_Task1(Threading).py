import time
def task1():
    for i in range(1,6,1):
        #time.sleep(1)
        print(i)

def task2():
    for i in range(11,16,1):
        #time.sleep(1)
        print(i)
#task1()
#task2()
import threading
t1 = threading.Thread(target=task1,daemon=True)
t2 = threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t2.join()
