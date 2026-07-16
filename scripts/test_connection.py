"""Verifies sandbox login and prints non-sensitive org info. Run: python scripts/test_connection.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from gci_salesforce_sync.connection import get_sandbox_connection


def main() -> None:
    try:
        sf = get_sandbox_connection()
    except RuntimeError as exc:
        print(f"Config error: {exc}")
        sys.exit(1)

    try:
        result = sf.query("SELECT Id, Name FROM Organization LIMIT 1")
    except Exception as exc:
        print(f"Login/connection failed: {exc}")
        sys.exit(1)

    org = result["records"][0]
    print("Connected to Salesforce sandbox successfully.")
    print(f"Org Name: {org['Name']}")
    print(f"Org Id:   {org['Id']}")
    print(f"Instance: {sf.sf_instance}")


if __name__ == "__main__":
    main()
