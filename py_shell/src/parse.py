from src.commands import *


def parse(input: str) -> int:
    result = 0

    if len(input) == 0:
        return result

    # 1st split into cmd
    # rest into *args
    cmd, *args = input.strip().split()

    match cmd:
        case 'pwd':
            result = pwd()
        case 'ls':
            # TODO: Take `*args`
            result = ls()
        case 'cd':
            result = cd(*args)
        case 'exit':
            result = my_exit()
        case _:
            pass

    return result
