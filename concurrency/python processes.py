import multiprocessing
import random
import time

def process():
    time.sleep(random.uniform(0, 1))
    print("Current time:", time.ctime())

if __name__ == "__main__":
    processes = []

    for i in range(3):
        p = multiprocessing.Process(target=process)
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("All processes have finished.")