from src import parse, prompt


def main() -> None:
    while True:
        command: str = prompt.prompt()
        parse.parse(command)
        print()  # new prompt to have space above


if __name__ == '__main__':
    main()
