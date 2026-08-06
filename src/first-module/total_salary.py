mockDataPath = './mock.txt'

def total_salary(path: str) -> tuple:
    try:
        with open(path, 'r', encoding="utf-8") as data:
            arr = []
            for el in data.readlines():
                if not el.strip():
                    continue
                s = el.strip()
                s = s.split(",")
                s = int(s.pop(1))
                arr.append(s)
            total = sum(arr)
            average = int(total / len(arr))
            return (total, average)
    except FileNotFoundError:
        return (0, 0)


# TEST
total, average = total_salary(mockDataPath)
print(total, average)