import multiprocessing
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed

# ---------------------------------------------------------------------------
# 04. Szálak
# ---------------------------------------------------------------------------


# 1. Várd meg mindkét szálat!
def task(name):
    time.sleep(0.1)
    print(name)


def thread_join_demo():
    threads = [threading.Thread(target=task, args=(name,)) for name in ("A", "B")]
    for t in threads:
        t.start()  # előbb mindkettő elindul...
    for t in threads:
        t.join()  # ...és csak utána várunk rájuk
    print("Kész")


# 2. Eredmények a szálkészletből
def square(number):
    return number * number


def thread_pool_demo():
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(square, n) for n in [2, 3, 4]]
        results = [f.result() for f in futures]  # beküldési sorrend
    print(results)  # [4, 9, 16]
    return results


# 3. Közös számláló zárolással
counter = 0
lock = threading.Lock()  # egyetlen, közös zár mindkét szálnak


def increment(times):
    global counter
    for _ in range(times):
        with lock:  # kritikus szakasz: olvasás + növelés + visszaírás
            counter += 1


def lock_demo():
    threads = [threading.Thread(target=increment, args=(1000,)) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(counter)  # 2000


# ---------------------------------------------------------------------------
# 06. Multiprocessing
# (a munkafüggvények modul szinten vannak, hogy a gyermekfolyamat importálni tudja)
# ---------------------------------------------------------------------------


# 1. Két külön folyamat
def worker(name):
    print(f"{name} kész")


def process_demo():
    processes = [multiprocessing.Process(target=worker, args=(name,)) for name in ("A", "B")]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
    print("Vége")


# 2. Négyzetek folyamattal (a fenti square függvényt használja)
def pool_demo():
    with multiprocessing.Pool(processes=2) as pool:
        results = pool.map(square, [1, 2, 3, 4])
    print(results)  # [1, 4, 9, 16]
    return results


# 3. Befejeződő munkák eredménye
def cube(number):
    return number**3


def process_pool_demo():
    with ProcessPoolExecutor() as executor:
        futures = [executor.submit(cube, n) for n in (2, 3, 4)]
        results = [f.result() for f in as_completed(futures)]  # befejezési sorrend
    print(sorted(results))  # [8, 27, 64]
    return sorted(results)


if __name__ == "__main__":
    print("--- Szálak ---")
    thread_join_demo()
    thread_pool_demo()
    lock_demo()

    # flush: a gyermekfolyamatok indítása előtt ürüljön ki a főfolyamat kimeneti puffere
    print("--- Multiprocessing ---", flush=True)
    process_demo()
    pool_demo()
    process_pool_demo()
