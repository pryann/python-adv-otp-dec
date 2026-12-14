from threading import Thread, current_thread
from time import perf_counter, sleep


def task(value):
    print("start task")
    sleep(1)
    print("done", value)


if __name__ == "__main__":
    start = perf_counter()

    threads = []
    for n in range(10_000):
        t = Thread(target=task, args=(n,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    stop = perf_counter()
    print(f"Complete: {stop - start:.4f} sec")
