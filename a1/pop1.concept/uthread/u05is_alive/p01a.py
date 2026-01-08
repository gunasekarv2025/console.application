'''
title:
example for is_alive method
'''

import threading
import time

count=0

def show(start=0, stop=0, step=1, threadName=None):
    global count
    for i in range(start, stop + 1, step):
        time.sleep(2)
        print(f"\nThread name: {threadName} = {i}", end="")
        count +=1

th1=threading.Thread(target=show, args=(10,50,10, "th1",), name="th1")
th2=threading.Thread(target=show, args=(100,500,100, "th2",), name="th2")
th3=threading.Thread(target=show, args=(1000,5000,1000, "th3",), name="th3")

th1.start()
th2.start()
th3.start()

while count != 15:
    time.sleep(2)
    print(f"\n{time.ctime()} : {th1.name} is alive {th1.is_alive()}", end="")
    print(f"\n{time.ctime()} : {th2.name} is alive {th2.is_alive()}", end="")
    print(f"\n{time.ctime()} : {th3.name} is alive {th3.is_alive()}", end="")

'''
output:
------
Thread name: th3 = 1000
Thread name: th1 = 10
Thread name: th2 = 100
Wed Jan  7 12:43:02 2026 : th1 is alive True
Wed Jan  7 12:43:02 2026 : th2 is alive True
Wed Jan  7 12:43:02 2026 : th3 is alive True
Thread name: th3 = 2000
Thread name: th1 = 20
Thread name: th2 = 200
Wed Jan  7 12:43:04 2026 : th1 is alive True
Wed Jan  7 12:43:04 2026 : th2 is alive True
Wed Jan  7 12:43:04 2026 : th3 is alive True
Thread name: th3 = 3000
Thread name: th1 = 30
Thread name: th2 = 300
Wed Jan  7 12:43:06 2026 : th1 is alive True
Wed Jan  7 12:43:06 2026 : th2 is alive True
Wed Jan  7 12:43:06 2026 : th3 is alive True
Thread name: th3 = 4000
Thread name: th1 = 40
Thread name: th2 = 400
Wed Jan  7 12:43:08 2026 : th1 is alive True
Wed Jan  7 12:43:08 2026 : th2 is alive True
Wed Jan  7 12:43:08 2026 : th3 is alive True
Thread name: th3 = 5000
Thread name: th1 = 50
Thread name: th2 = 500
Wed Jan  7 12:43:10 2026 : th1 is alive True
Wed Jan  7 12:43:10 2026 : th2 is alive False
Wed Jan  7 12:43:10 2026 : th3 is alive False
'''
