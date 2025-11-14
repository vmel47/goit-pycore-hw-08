from utils import parse_input
from data_storage import load_data, save_data
from commands_handler import run_command, is_savable_command


def main():
    book = load_data()

    while True:
        user_input = input("Enter a command: ")
        try:
            command, *args = parse_input(user_input)
        except ValueError:
            continue

        print(run_command(command, args, book))

        if is_savable_command(command):
            save_data(book)

        if command in ("close", "exit"):
            break


if __name__ == "__main__":
    main()
