import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)
directoryPath: str = sys.argv[1]

def visual_dirs(path: str):
    p = Path(path)
    if p.exists() != True:
        print(Fore.RED + "File not found.")
        return FileNotFoundError
    if p.is_dir() != True:
        print(Fore.RED + "File is not directory!")
        return
    print(f"{Fore.BLUE}{Style.BRIGHT}{p.name}/")
    for el in sorted(p.rglob('*')):
        relative = el.relative_to(p)
        depth = len(relative.parts)
        indent = "\t" * depth
        if el.is_dir():
            name_with_splash = f"{el.name}/"
            print(f"{indent}{Fore.GREEN}{name_with_splash}")
        else:
            print(f"{indent}{Fore.CYAN}{Style.BRIGHT}{el.name}")


visual_dirs(directoryPath)