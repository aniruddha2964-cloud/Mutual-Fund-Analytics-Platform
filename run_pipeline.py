
from pathlib import Path
import subprocess
import sys


def run_pipeline():
    """Run all mutual fund analytics pipeline scripts in sequence."""

    project_root = Path(__file__).resolve().parent

    scripts = [
        "script/data_ingestion.py",
        "script/data_cleaning.py",
        "script/database_setup.py",
        "script/recommender.py",
    ]

    for script in scripts:
        script_path = project_root / script

        if not script_path.exists():
            raise FileNotFoundError(f"Script not found: {script_path}")

        print(f"\nRunning: {script}")
        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=project_root,
            check=True
        )

        print(f"Completed: {script}")

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
