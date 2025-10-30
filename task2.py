from multiprocessing import Process
from os import getpid
from time import sleep


def printer() -> None:
    for i in range(1, 11):
        print(f"TID [{getpid()}]: {i}")
        sleep(1)


if __name__ == "__main__":
    processes = []
    for _ in range(3):
        processes.append(Process(target=printer))

    for p in processes:
        p.start()

    for p in processes:
        p.join()
