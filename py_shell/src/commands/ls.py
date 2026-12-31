import os


def ls() -> int:
    dir_items: list[str] = os.listdir()

    for item in dir_items:
        print(item)

    return 0
