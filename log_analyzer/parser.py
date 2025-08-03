import json
from typing import List

def parse_logs(path: str, date_filter: str = None) -> List[dict]:
    logs = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            try:
                log = json.loads(line)
                timestamp = log.get("@timestamp") or log.get("timestamp")
                if not timestamp:
                    continue
                log_date = timestamp[:10]
                if not date_filter or log_date == date_filter:
                    logs.append(log)
            except json.JSONDecodeError:
                print("Ошибка JSON:", line)
    print(f"Найдено {len(logs)} логов после фильтрации по дате")
    return logs