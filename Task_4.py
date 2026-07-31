def parse_input(user_input):
    """Parse user intput into command and arguments."""
    parts = user_input.strip().split()

    if not parts:
        return "", []

    command, *args = parts
    return command.lower(), *args
    


def find_contact(name, contacts):
    """Finds contacts."""
    normalized_name = name.casefold()

    for saved_name in contacts:
        if saved_name.casefold() == normalized_name:
            return saved_name

    return None


def add_contact(args, contacts):
    """Adds a contact to the contacts dictionary."""
    if len(args) != 2:
        return "Invalid command. Use: add username phone"

    name, phone = args
    saved_name = find_contact(name, contacts)

    if saved_name is not None:
        contacts[saved_name] = phone
    else:
        contacts[name] = phone

    return "Contact added successfully."


def change_contact(args, contacts):
    """Changes a contact's phone number."""
    if len(args) != 2:
        return "Invalid command. Use: change username phone"

    name, new_phone = args
    saved_name = find_contact(name, contacts)

    if saved_name is None:
        return "Contact not found."

    contacts[saved_name] = new_phone
    return "Contact updated."


def show_phone(args, contacts):
    """Shows a contact's phone number."""
    if len(args) != 1:
        return "Invalid command. Use: phone username"

    name = args[0]
    saved_name = find_contact(name, contacts)

    if saved_name is None:
        return "Contact not found."

    return contacts[saved_name]


def show_all(args, contacts):
    """Return all saved contacts"""

    if args:
        return "Invalid command. Use: all"

    if not contacts:
        return "No contacts found."

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    """Run the assistant bot loop."""

    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            if args:
                print("Invalid command.")
                continue

            print("Good bye!")
            break

        elif command == "hello":
            if args:
                print("Invalid command.")
            else:
                print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(args, contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
