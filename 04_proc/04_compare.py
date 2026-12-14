from multiprocessing import Process
import time


def generate_primes():
    primes = []
    for i in range(2, 20_000):
        for j in range(2, i):
            if i % j == 0:
                break
        else:
            primes.append(i)
    return primes


def test_sync_code():
    for _ in range(8):
        generate_primes()


def test_multi_processing():
    process_list = []

    for _ in range(8):  # 2 processes
        process = Process(target=generate_primes)
        process.start()
        process_list.append(process)

    for process in process_list:
        process.join()


if __name__ == "__main__":  # This is needed to run processes on Windows
    start = time.perf_counter()
    test_sync_code()
    finish = time.perf_counter()
    print(f"Sync complete: {finish - start: 0.4f} sec.")

    start = time.perf_counter()
    # test_sync_code()
    test_multi_processing()
    finish = time.perf_counter()
    print(f"Multiprocessing complete: {finish - start: 0.4f} sec.")
