def generate_average_report(logs: list):
    if not logs:
        print("Нет данных для отчета.")
        return

    totals = {}
    counts = {}

    for log in logs:
        url = log.get("url")
        time = log.get("response_time")

        if url is None or time is None:
            continue

        totals[url] = totals.get(url, 0) + time
        counts[url] = counts.get(url, 0) + 1

    print("Отчёт по среднему времени отклика:")
    print("-" * 50)
    for url in sorted(totals):
        avg = totals[url] / counts[url]
        print(f"{url:<35} | среднее время: {avg:.3f} сек | кол-во: {counts[url]}")