import multiprocessing
import os

def SumEven(): 
    print("SumEven process Started with pid : ",os.getpid())
    print("PID of parent of sumEven is PPID : ",os.getppid())
def SumOdd():
    print("SumOdd process  started with pid : ",os.getpid())
    print("PID of parents of sumOdd is PPID : ",os.getppid())
        
def main():
    print("Main Process  Started with PID : ",os.getpid())
    print("PID of parent process of main process : ",os.getppid())


    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main Thread Terminated")    

if __name__ == "__main__":
    main()