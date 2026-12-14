from multiprocessing import Process
from time import perf_counter, sleep


def task():
    sleep(1)


if __name__ == "__main__":
    start = perf_counter()
    # task()
    # task()
    # task()
    p1 = Process(target=task)
    p2 = Process(target=task)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    end = perf_counter()
    print(f"{end - start: .4f} sec")
