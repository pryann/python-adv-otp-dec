from concurrent.futures import ThreadPoolExecutor
from random import uniform
from threading import Lock
from time import sleep


account_balance = 1000


def update_money(lock, transaction, amount):
    global account_balance

    print(f"{transaction}  start")
    with lock:
        account_balance_copy = account_balance
        account_balance_copy += amount
        sleep(uniform(0, 1))
        account_balance = account_balance_copy
    print(f"{transaction} end")


if __name__ == "__main__":
    lock = Lock()
    print(account_balance)
    transactions = [("deposit", 200), ("withdraw", -100)]
    with ThreadPoolExecutor(max_workers=2) as ex:
        for t, a in transactions:
            ex.submit(update_money, lock, t, a)
    print(account_balance)
