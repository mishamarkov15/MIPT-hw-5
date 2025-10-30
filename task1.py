from multiprocessing import Process, Manager, managers


def cubes(storage: managers.ValueProxy) -> None:
    storage['cubes'] = [i**3 for i in range(1, 11)]


def squares(storage: managers.ValueProxy) -> None:
    storage['squares'] = [i**2 for i in range(1, 11)]


if __name__ == "__main__":
    m = Manager()
    result_dict = m.dict()

    p1 = Process(target=cubes, args=(result_dict,))
    p2 = Process(target=squares, args=(result_dict,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()

    for k, v in result_dict.items():
        print(f"{k}: {v}")
