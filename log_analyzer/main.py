import argparse
from parser import parse_logs
from reports.average_report import generate_average_report  # пример

def main():
    parser = argparse.ArgumentParser(description="Log Analyzer")
    parser.add_argument("--file", required=True, help="Путь к файлу")
    parser.add_argument("--report", required=True, choices=["average"], help="Тип отчета ( только средние значение 'average')")
    parser.add_argument("--date", help="Фильтр по дате в формате ГГГГ-ММ-ДД")

    args = parser.parse_args()
    logs = parse_logs(args.file, args.date)

    if args.report == "average":
        generate_average_report(logs)

if __name__ == "__main__":
    main()