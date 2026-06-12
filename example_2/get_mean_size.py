import sys
import re


def get_mean_size(ls_output: str) -> float:
    sizes = []
    for line in ls_output.strip().split("\n"):
        # Пропускаем пустые строки и заголовок 'total'
        if not line or line.startswith("total"):
            continue

        # Используем регулярное выражение для надёжного парсинга
        # Формат: права, ссылки, владелец, группа, размер, дата, имя
        match = re.match(r"^[^ ]+\s+\d+\s+[^ ]+\s+[^ ]+\s+(\d+)", line)
        if match:
            size = int(match.group(1))
            sizes.append(size)

    return sum(sizes) / len(sizes) if sizes else 0


if __name__ == "__main__":
    data: str = sys.stdin.read()
    mean_size: float = get_mean_size(data)
    print(mean_size)
