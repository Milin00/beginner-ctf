
import json
from pathlib import Path

from jsonschema import Draft202012Validator


def main():
    schema_path = Path("challenge_data/schema/challenge.schema.json")

    with schema_path.open("r", encoding="utf-8") as file:
        schema = json.load(file)

    # JSON Schema自体の構造を検証
    Draft202012Validator.check_schema(schema)

    print("JSON Schema is valid.")


if __name__ == "__main__":
    main()
