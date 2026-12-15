from concurrent.futures import ThreadPoolExecutor, as_completed

import concurrent


def speak(text):
    print(f"Say: {text}")
    return f"I told: {text}"


if __name__ == "__main__":
    with ThreadPoolExecutor() as ex:
        args = ["Banana", "Poopaye"]
        futures = [ex.submit(speak, arg) for arg in args]
        # print([f.result() for f in as_completed(futures)])
        # if you want a correct order, not the completition order
        print([future.result() for future in futures])
