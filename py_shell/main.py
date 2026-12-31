from src import parse, prompt


def main() -> None:
    while True:
        command: str = prompt.prompt()

        result: int = parse.parse(command)
        if result != 0:
            break

        print()  # new prompt to have space above


if __name__ == '__main__':
    main()
