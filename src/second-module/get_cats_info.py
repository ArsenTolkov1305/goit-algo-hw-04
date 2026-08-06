mockDataPath = "./mock.txt"

# rich
from rich.console import Console
console = Console()
# Я поставив rich, щоб нормально бачити вивід данних :)

def get_cats_info(path: str) -> list:
    try:
        with open(path, 'r', encoding="utf-8") as data:
            arr = []
            for el in data.readlines():
                el = el.strip()
                el = el.split(",")
                if len(el) == 3:
                    arr.append({
                    "id": el[0],
                    "name": el[1],
                    "age": el[2],
                    })
            return arr
    except FileNotFoundError:
        return []

# TEST
console.print(get_cats_info(mockDataPath))