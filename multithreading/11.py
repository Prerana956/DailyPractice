import threading 
import time

'''
task1() prints Hello three times.
range(3) means the loop runs 3 times.
sleep(2) pauses this thread for 2 seconds after each print.
'''
def task1():
    for i in range(3):
        print("Hello")
        time.sleep(2)

'''
task2() prints Welcome three times.
sleep(1) pauses this thread for 1 second after each prin
'''
def task2():
    for i in range(3):
        print("Welcome")
        time.sleep(1)

'''
t1 is the first thread.
t2 is the second thread.
target=task1 tells Python to execute task1() when the thread starts.
target=task2 tells Python to execute task2() when the thread starts.
'''
t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

'''
This starts both threads.
Now both functions can make progress concurrently.
'''
t1.start()
t2.start()

'''
This tells the main program to wait until both threads complete their execution.
'''
t1.join()
t2.join()

print("Program completed")