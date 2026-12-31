from src.commands import exit, ls, pwd


def parse(input: str) -> int:
    result = 0

    if len(input) == 0:
        return result

    match input:
        case 'pwd':
            result = pwd()
        case 'ls':
            result = ls()
        case 'exit':
            result = exit()
        case _:
            pass

    return result
