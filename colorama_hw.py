import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)


def print_tree(directory_path: Path, prefix: str = "", is_last: bool = True):
    try:
        connector = "┗━━ " if is_last else "┣━━ "
        
        if directory_path.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}{Style.BRIGHT}📂 {directory_path.name}/")
        else:
            print(f"{prefix}{connector}{Fore.GREEN}📜 {directory_path.name}")
        
        if directory_path.is_dir():
            try:
                items = sorted(directory_path.iterdir(), 
                             key=lambda x: (not x.is_dir(), x.name.lower()))
            except PermissionError:
                print(f"{prefix}    {Fore.RED}[Немає доступу]")
                return
            
            extension = "    " if is_last else "┃   "
            for index, item in enumerate(items):
                is_last_item = (index == len(items) - 1)
                print_tree(item, prefix + extension, is_last_item)
    
    except Exception as e:
        print(f"{Fore.RED}Помилка при обробці {directory_path}: {e}")


def visualize_directory_structure(path: str):
    directory = Path(path)
    
    if not directory.exists():
        print(f"{Fore.RED}❌ Помилка: Шлях '{path}' не існує!")
        sys.exit(1)
    
    if not directory.is_dir():
        print(f"{Fore.RED}❌ Помилка: '{path}' не є директорією!")
        sys.exit(1)
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*60}")
    print(f"{Fore.CYAN}{Style.BRIGHT}Структура директорії: {directory.absolute()}")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*60}\n")
    
    print(f"{Fore.BLUE}{Style.BRIGHT}📦 {directory.name}/")

    try:
        items = sorted(directory.iterdir(), 
                      key=lambda x: (not x.is_dir(), x.name.lower()))
    except PermissionError:
        print(f"{Fore.RED}❌ Помилка: Немає доступу до директорії '{path}'")
        sys.exit(1)
    
    for index, item in enumerate(items):
        is_last = (index == len(items) - 1)
        print_tree(item, "", is_last)
    
    print(f"\n{Fore.CYAN}{'='*60}\n")


def main():

    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}⚠️  Використання: python colorama.py <шляx>")
        print(f"{Fore.YELLOW}Приклад: python colorama3.py /home/user/Documents")
        sys.exit(1)
    
    directory_path = sys.argv[1]
    
    visualize_directory_structure(directory_path)


if __name__ == "__main__":
    main()
