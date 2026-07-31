import sys
from pathlib import Path

from colorama import Fore, Style, init

init(autoreset=True)


def show_directory_tree(directory: Path, level: int = 0) -> None:
    """Display the directory tree structure starting from the given directory (colored)."""

    indent = "    " * level

    try:
        items = sorted(directory.iterdir(), key=lambda item: item.name.lower())
    except PermissionError:
        print(f"{indent}{Fore.RED}[Немає доступу]")
        return
    except OSError as error:
        print(f"{indent}{Fore.RED}[Помилка читання: {error}]")
        return

    for item in items:
        if item.is_dir():
            print(f"{indent}{Fore.BLUE}{item.name}/{Style.RESET_ALL}")
            show_directory_tree(item, level + 1)

        elif item.is_file():
            print(f"{indent}{Fore.GREEN}{item.name}{Style.RESET_ALL}")


def main() -> None:
    """Validate the command-line argument and display the directory."""
    if len(sys.argv) != 2:
        script_name = Path(sys.argv[0]).name

        print(f"{Fore.RED}Помилка: передайте один шлях до директорії.")
        print(f'Приклад: python {script_name} "C:\\Users\\nazar\\Pictures"')
        sys.exit(1)

    directory = Path(sys.argv[1]).expanduser()

    if not directory.exists():
        print(f"{Fore.RED}Помилка: шлях '{directory}' не існує.")
        sys.exit(1)

    if not directory.is_dir():
        print(f"{Fore.RED}Помилка: шлях '{directory}' не є директорією.")
        sys.exit(1)

    directory = directory.resolve()

    print(f"{Fore.BLUE}{directory.name}/{Style.RESET_ALL}")

    show_directory_tree(directory, level=1)


if __name__ == "__main__":
    main()
