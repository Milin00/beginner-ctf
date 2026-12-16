
import json
from pathlib import Path

from jsonschema import Draft202012Validator


def load_json(path: Path):
    """JSONファイルを読み込む。"""

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate_challenge(challenge, schema):
    """問題データがJSON Schemaに適合するか検証する。"""

    validator = Draft202012Validator(schema)

    return list(validator.iter_errors(challenge))



def validate_referenced_files(challenge, challenge_dir: Path):
    """
    JSONで指定されたファイルの存在とパスを検証する。
    絶対パスと問題ディレクトリ外へのアクセスを禁止する。
    """

    root_dir = challenge_dir.resolve()

    paths = [
        challenge["description"],
        challenge["learning_objectives"],
        challenge["explanation"],
        *challenge["hints"],
    ]

    errors = []

    for relative_path in paths:
        # 絶対パスの使用を禁止
        if Path(relative_path).is_absolute():
            errors.append(
                f"Absolute path is not allowed: {relative_path}"
            )
            continue

        file_path = (root_dir / relative_path).resolve()

        # 問題ディレクトリ外へのアクセスを防止
        try:
            file_path.relative_to(root_dir)
        except ValueError:
            errors.append(
                f"Path is outside challenge directory: {relative_path}"
            )
            continue

        if not file_path.is_file():
            errors.append(
                f"Referenced file does not exist: {relative_path}"
            )

    return errors
