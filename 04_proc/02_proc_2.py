from multiprocessing import Process
from time import perf_counter, sleep


def task():
    sleep(1)


def main():
    procs = []
    for _ in range(16):
        p = Process(target=task)
        p.start()
        procs.append(p)

    for p in procs:
        p.join()


if __name__ == "__main__":
    start = perf_counter()
    main()
    end = perf_counter()
    print(f"{end - start: .4f} sec")
