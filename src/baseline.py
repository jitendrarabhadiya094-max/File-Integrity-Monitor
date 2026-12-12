import json
from pathlib import Path
from src.hasher import calculate_sha256


def create_baseline(folder_path, baseline_file):
    folder = Path(folder_path)
    baseline = {}

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(folder))
            file_hash = calculate_sha256(file_path)

            if file_hash is not None:
                baseline[relative_path] = file_hash

    with open(baseline_file, "w") as file:
        json.dump(baseline, file, indent=4)

    return baseline
