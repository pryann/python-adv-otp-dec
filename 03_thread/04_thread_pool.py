from concurrent.futures import ThreadPoolExecutor
from threading import Thread
from time import ctime, sleep, time


def log_service(thread_name, delay):
    while logging:
        sleep(delay)
        print(f"{thread_name}: {ctime(time())}")


if __name__ == "__main__":
    max_task = 5
    logging = True

    with ThreadPoolExecutor(max_workers=5) as ex:
        args = ((f"Thread-{i}", i + 1) for i in range(max_task))
        # print(next(args))
        # print(*zip(*args))
        ex.map(log_service, *zip(*args))
        sleep(10)
        logging = False
