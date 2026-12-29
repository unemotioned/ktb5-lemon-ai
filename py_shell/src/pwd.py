import os


# TODO: Invoke like a shell command
def pwd() -> None:
    cwd = os.getcwd()
    print(cwd)
