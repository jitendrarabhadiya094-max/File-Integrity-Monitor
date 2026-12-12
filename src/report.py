import json
from datetime import datetime
from pathlib import Path


def generate_report(changes, report_directory="reports"):
    report_path = Path(report_directory)
    report_path.mkdir(parents=True, exist_ok=True)

    report = {
        "timestamp": datetime.now().isoformat(),
        "total_changes": len(changes),
        "changes": changes
    }

    filename = datetime.now().strftime("report_%Y%m%d_%H%M%S.json")
    file_path = report_path / filename

    with open(file_path, "w") as file:
        json.dump(report, file, indent=4)

    return file_path
