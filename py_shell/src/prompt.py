import os


# TODO: Show host name, user and strip hoem directory
def prompt() -> str:
    print(os.getcwd())
    command: str = input('>>> ')
    return command
