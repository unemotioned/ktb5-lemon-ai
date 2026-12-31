from .ls import ls
from .pwd import pwd


def parse(input: str) -> None:
    if len(input) == 0:
        return

    match input:
        case 'pwd':
            pwd()
        case 'ls':
            ls()
