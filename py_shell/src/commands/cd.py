import os


# TODO: Sort dot items, directory, files
def cd(*args: str) -> int:
    path = os.path.expanduser('~')

    if len(args) > 1:
        print('ERROR: cd command only takes 0 or 1 number of argument')
        return 0
    elif len(args) == 1:
        path = os.path.expanduser(args[0])

    try:
        os.chdir(path)
    except FileNotFoundError:
        print(f'ERROR: Directory {path} is not found')
        return 0

    return 0
