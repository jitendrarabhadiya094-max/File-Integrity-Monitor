import json
from pathlib import Path
from src.hasher import calculate_sha256


def check_integrity(folder_path, baseline_file):
    folder = Path(folder_path)

    with open(baseline_file, "r") as file:
        baseline = json.load(file)

    current_files = {}

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(folder))
            file_hash = calculate_sha256(file_path)

            if file_hash is not None:
                current_files[relative_path] = file_hash

    changes = []

    for file_name, current_hash in current_files.items():
        if file_name not in baseline:
            changes.append({
                "file": file_name,
                "status": "NEW"
            })

        elif baseline[file_name] != current_hash:
            changes.append({
                "file": file_name,
                "status": "MODIFIED"
            })

    for file_name in baseline:
        if file_name not in current_files:
            changes.append({
                "file": file_name,
                "status": "DELETED"
            })

    return changes
