from .average_report import generate_average_report


REPORTS = {
    "average": generate_average_report,
}


def get_report_generator(report_name):
    if report_name not in REPORTS:
        raise ValueError(f"Unknown report type: {report_name}")
    return REPORTS[report_name]