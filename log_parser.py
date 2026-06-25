from models import LogEntry
from validators import sanitize_line

def read_logs(file_path: str):
    entries = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                result = sanitize_line(line)
                if result is not None:
                    dt, level, message = result
                    entry = LogEntry(dt, level, message)
                    entries.append(entry)
    except FileNotFoundError:
        print(f"Ошибка: файл '{file_path}' не найден.")
        return []
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return []
    return entries

if __name__ == "__main__":
    logs = read_logs("logs.txt")
    print(f"Прочитано записей: {len(logs)}")
    for entry in logs[:3]:  # покажем первые 3
        print(entry)