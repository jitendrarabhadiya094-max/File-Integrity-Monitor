from pathlib import Path

from src.baseline import create_baseline
from src.monitor import check_integrity
from src.logger import log_changes
from src.report import generate_report


DATA_FOLDER = "data"
BASELINE_FILE = "reports/baseline.json"


def main():
    while True:
        print("\n===== FILE INTEGRITY MONITOR =====")
        print("1. Create Baseline")
        print("2. Check File Integrity")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            baseline = create_baseline(
                DATA_FOLDER,
                BASELINE_FILE
            )

            print("\nBaseline created successfully!")
            print("Total files:", len(baseline))

        elif choice == "2":
            if not Path(BASELINE_FILE).exists():
                print("\nBaseline not found!")
                print("Please create a baseline first.")
                continue

            changes = check_integrity(
                DATA_FOLDER,
                BASELINE_FILE
            )

            log_changes(changes)
            report_file = generate_report(changes)

            if changes:
                print("\nChanges detected!")

                for change in changes:
                    print(
                        change["file"],
                        "->",
                        change["status"]
                    )
            else:
                print("\nNo changes detected.")

            print("\nJSON Report saved:", report_file)

        elif choice == "3":
            print("\nExiting File Integrity Monitor. Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
