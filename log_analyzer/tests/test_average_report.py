from reports.average_report import generate_average_report


def test_generate_average_report():
    logs = [
        {"endpoint": "/api/a", "response_time": 100.0},
        {"endpoint": "/api/a", "response_time": 200.0},
        {"endpoint": "/api/b", "response_time": 300.0},
    ]

    report, headers = generate_average_report(logs)
    report_dict = {row[0]: row[2] for row in report}

    assert headers == ["Endpoint", "Request Count", "Avg Response Time"]
    assert report_dict["/api/a"] == 150.0
    assert report_dict["/api/b"] == 300.0