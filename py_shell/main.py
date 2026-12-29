import sys

from src import parse


def main(args: list[str]) -> None:
    parse.parse(args)


if __name__ == "__main__":
    main(sys.argv)
