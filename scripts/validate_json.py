#!/usr/bin/env python3
import json
from pathlib import Path

DATA_DIR = Path("data")


def main() -> None:
    files = sorted(DATA_DIR.glob("*.json"))

    if not files:
        raise SystemExit("No se encontraron archivos JSON en data/")

    has_error = False

    for file_path in files:
        try:
            with file_path.open("r", encoding="utf-8") as file:
                json.load(file)

            print(f"OK   {file_path}")

        except Exception as error:
            has_error = True
            print(f"FAIL {file_path}: {error}")

    if has_error:
        raise SystemExit(1)

    print("\nTodos los JSON son válidos.")


if __name__ == "__main__":
    main()
