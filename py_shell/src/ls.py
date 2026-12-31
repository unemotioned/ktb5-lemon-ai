import os


def ls() -> None:
    dir_items: list[str] = os.listdir()
    for item in dir_items:
        print(item)
