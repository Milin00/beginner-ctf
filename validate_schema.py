
import copy
from pathlib import Path

from challenges.services.challenge_validator import (
    load_json,
    validate_challenge,
    validate_referenced_files,
)


BASE_DIR = Path(__file__).resolve().parent

SCHEMA_PATH = (
    BASE_DIR / "challenge_data" / "schema" / "challenge.schema.json"
)

CHALLENGE_PATH = (
    BASE_DIR / "challenge_data" / "web" / "web-001" / "challenge.json"
)


def test_referenced_files(challenge, challenge_dir):
    """
    ファイル参照検証の異常系テスト。
    """

    # 存在しないファイル
    invalid_missing = copy.deepcopy(challenge)
    invalid_missing["description"] = "missing.md"

    errors = validate_referenced_files(
        invalid_missing,
        challenge_dir,
    )

    assert errors, "Missing file was accepted."
    print("[PASS] Missing file was rejected.")

    # 問題ディレクトリ外への相対パス
    invalid_traversal = copy.deepcopy(challenge)
    invalid_traversal["description"] = "../secret.md"

    errors = validate_referenced_files(
        invalid_traversal,
        challenge_dir,
    )

    assert errors, "Path traversal was accepted."
    print("[PASS] Path traversal was rejected.")

    # 絶対パス
    invalid_absolute = copy.deepcopy(challenge)
    invalid_absolute["description"] = str(
        (challenge_dir / "description.md").resolve()
    )

    errors = validate_referenced_files(
        invalid_absolute,
        challenge_dir,
    )

    assert errors, "Absolute path was accepted."
    print("[PASS] Absolute path was rejected.")


def main():
    schema = load_json(SCHEMA_PATH)
    challenge = load_json(CHALLENGE_PATH)

    # 問題データのディレクトリ
    challenge_dir = CHALLENGE_PATH.parent

    # 正常データのSchema検証
    valid_errors = validate_challenge(challenge, schema)

    if valid_errors:
        print("[FAIL] Valid challenge was rejected.")

        for error in valid_errors:
            print(f"- {error.json_path}: {error.message}")

        return

    print("[PASS] Valid challenge was accepted.")

    # Markdownファイルの存在・パス検証
    file_errors = validate_referenced_files(
        challenge,
        challenge_dir,
    )

    if file_errors:
        print("[FAIL] Referenced files validation failed.")

        for error in file_errors:
            print(f"- {error}")

        return

    print("[PASS] All referenced files exist.")

    # ファイル参照の異常系テスト
    test_referenced_files(
        challenge,
        challenge_dir,
    )

    # 不正データのSchema検証
    invalid_challenge = copy.deepcopy(challenge)
    invalid_challenge["category"] = "invalid-category"

    invalid_errors = validate_challenge(
        invalid_challenge,
        schema,
    )

    if not invalid_errors:
        print("[FAIL] Invalid challenge was accepted.")
        return

    print("[PASS] Invalid challenge was rejected.")

    for error in invalid_errors:
        print(f"- {error.json_path}: {error.message}")


if __name__ == "__main__":
    main()
