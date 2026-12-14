from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter, sleep


def proc(sec):
    sleep(sec)
    return f"value: {sec}"


def main():
    with ProcessPoolExecutor() as ex:
        results = [ex.submit(proc, i) for i in range(10)]
        for result in as_completed(results):
            print(result.result())


if __name__ == "__main__":
    start = perf_counter()
    main()
    end = perf_counter()
    print(f"{end - start: .4f} sec")
