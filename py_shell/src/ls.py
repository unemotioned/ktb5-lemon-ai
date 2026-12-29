import os


def ls() -> None:
    cwd: str = os.getcwd()
    print(f'cwd: {cwd}')

    dir_items: list[str] = os.listdir()
    for item in dir_items:
        print(item)
