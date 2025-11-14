from bot import (
    add_contact,
    change,
    show_phone,
    show_all,
    add_birthday,
    show_birthday,
    birthdays,
)


def run_command(command: str, args, book) -> str:
    commands = {
        "close": lambda: "Good bye!",
        "exit":  lambda: "Good bye!",
        "hello": lambda: "How can I help you?",
        "add":   lambda: add_contact(args, book),
        "change": lambda: change(args, book),
        "phone":  lambda: show_phone(args, book),
        "all":    lambda: show_all(book),
        "add-birthday":  lambda: add_birthday(args, book),
        "show-birthday": lambda: show_birthday(args, book),
        "birthdays":     lambda: birthdays(book),
    }

    func = commands.get(command)
    if func is None:
        return "Invalid command."

    return func()


def is_savable_command(command: str) -> bool:
    savable_commands = ("add", "change", "add-birthday")
    return command in savable_commands
