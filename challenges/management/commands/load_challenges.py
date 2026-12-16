
from pathlib import Path
from django.db import transaction
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from challenges.models import Challenge,Tag
from challenges.services.challenge_validator import (
    load_json,
    validate_challenge,
    validate_referenced_files,
)

CHALLENGE_DATA_DIR = settings.BASE_DIR / "challenge_data"

SCHEMA_PATH = (
    CHALLENGE_DATA_DIR / "schema" / "challenge.schema.json"
)

class Command(BaseCommand):
    help = "Load and synchronize CTF challenges from challenge_data."

    def handle(self, *args, **options):
        challenge_files = self.collect_challenge_files()

        self.stdout.write(
            f"Found {len(challenge_files)} challenge(s)."
        )

        validated_challenges, errors = (
            self.validate_challenge_data(challenge_files)
        )

        if errors:
            self.stderr.write(
                self.style.ERROR("Challenge validation failed.")
            )

            for error in errors:
                self.stderr.write(f"- {error}")

            raise CommandError(
                f"{len(errors)} validation error(s) found."
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully validated "
                f"{len(validated_challenges)} challenge(s)."
            )
        )

    def collect_challenge_files(self):
        """challenge.jsonをすべて収集する。"""

        if not CHALLENGE_DATA_DIR.is_dir():
            raise CommandError(
                f"Challenge data directory not found: {CHALLENGE_DATA_DIR}"
            )

        if not SCHEMA_PATH.is_file():
            raise CommandError(
                f"JSON Schema not found: {SCHEMA_PATH}"
            )

        challenge_files = sorted(
            CHALLENGE_DATA_DIR.glob("*/*/challenge.json")
        )

        if not challenge_files:
            raise CommandError("No challenge.json files found.")

        return challenge_files


    def validate_challenge_data(self, challenge_files):
        """すべての問題データを検証する。"""

        schema = load_json(SCHEMA_PATH)

        validated_challenges = []
        errors = []
        challenge_ids = set()

        for path in challenge_files:
            challenge_dir = path.parent

            try:
                challenge = load_json(path)
            except (OSError, ValueError) as error:
                errors.append(f"{path}: JSON読み込み失敗: {error}")
                continue

            # JSON Schema検証
            schema_errors = validate_challenge(challenge, schema)

            for error in schema_errors:
                errors.append(
                    f"{path}: {error.message}"
                )

            # JSON Schemaに適合しないデータは後続検証しない
            if schema_errors:
                continue

            # IDとディレクトリ名の整合性
            if challenge["id"] != challenge_dir.name:
                errors.append(
                    f"{path}: ID '{challenge['id']}' "
                    f"does not match directory name '{challenge_dir.name}'."
                )

            # カテゴリーと親ディレクトリ名の整合性
            if challenge["category"] != challenge_dir.parent.name:
                errors.append(
                    f"{path}: Category '{challenge['category']}' "
                    f"does not match directory name "
                    f"'{challenge_dir.parent.name}'."
                )

            # ID重複検証
            challenge_id = challenge["id"]

            if challenge_id in challenge_ids:
                errors.append(
                    f"{path}: Duplicate challenge ID: {challenge_id}"
                )
            else:
                challenge_ids.add(challenge_id)

            # Markdownファイル検証
            file_errors = validate_referenced_files(
                challenge,
                challenge_dir,
            )

            for error in file_errors:
                errors.append(f"{path}: {error}")

            validated_challenges.append(challenge)

        return validated_challenges, errors

    def sync_challenges(self, validated_challenges):
        synced_ids = set()
        with transaction.atomic():

            for data in validated_challenges:
                challenge, created = Challenge.objects.update_or_create(
                    id=data["id"],
                    defaults={
                        "title": data["title"],
                        "category": data["category"],
                        "difficulty": data["difficulty"],
                        "flag": data["flag"],
                        "is_published": data["is_published"],
                    },
                )

                synced_ids.add(data["id"])

                tags = []

                for tag_name in data["tags"]:
                    tag, created = Tag.objects.get_or_create(
                        name=tag_name
                    )
                    tags.append(tag)

                challenge.tags.set(tags)

            Challenge.objects.exclude(
                id__in=synced_ids
                ).update(
                    is_published=False
                )
            