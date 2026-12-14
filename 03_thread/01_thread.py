from threading import Thread, current_thread
from time import perf_counter, sleep


thread = current_thread()
print(thread.name)


def task():
    print("start task")
    sleep(1)
    print("done")


if __name__ == "__main__":
    start = perf_counter()
    # task()
    # task()
    # task()
    t1 = Thread(target=task)
    t2 = Thread(target=task)
    t3 = Thread(target=task)
    t1.start()
    t2.start()
    t3.start()
    t1.join()
    t2.join()
    t3.join()
    stop = perf_counter()
    print(f"Complete: {stop - start:.4f} sec")
