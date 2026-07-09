"""Register a new ECS task definition revision with production env settings."""

import json
import os
import subprocess
import sys

REGION = os.environ.get("AWS_REGION", "ap-south-1")
TASK_FAMILY = "hospital-management-system-task"
DB_HOST = "hospital-management-system-db.cbcmqg4sw5hg.ap-south-1.rds.amazonaws.com"


def read_password(path: str) -> str:
    """Read DB password from file; tolerate UTF-16 (PowerShell) or UTF-8."""
    raw = open(path, "rb").read()
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8")
    return text.strip().strip("\x00")


def main() -> int:
    password_path = os.path.join(os.environ.get("TEMP", "/tmp"), "hms-db-pass.txt")
    db_password = read_password(password_path)

    database_url = (
        f"mysql+pymysql://hospital_admin:{db_password}@{DB_HOST}:3306/hospital_db"
    )

    result = subprocess.run(
        [
            "aws",
            "ecs",
            "describe-task-definition",
            "--task-definition",
            TASK_FAMILY,
            "--region",
            REGION,
            "--output",
            "json",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    task_def = json.loads(result.stdout)["taskDefinition"]

    container = task_def["containerDefinitions"][0]
    container["environment"] = [
        {"name": "FLASK_ENV", "value": "production"},
        {"name": "DATABASE_URL", "value": database_url},
        {"name": "SESSION_COOKIE_SECURE", "value": "false"},
        {"name": "PREFERRED_URL_SCHEME", "value": "http"},
        {"name": "SEED_DEFAULT_USERS", "value": "true"},
        {"name": "DEFAULT_ADMIN_PASSWORD", "value": os.environ.get("DEFAULT_ADMIN_PASSWORD", "Admin@test123")},
        {"name": "DEFAULT_STAFF_PASSWORD", "value": os.environ.get("DEFAULT_STAFF_PASSWORD", "Staff@test123")},
        {"name": "DEFAULT_PATIENT_PASSWORD", "value": os.environ.get("DEFAULT_PATIENT_PASSWORD", "Patient@test123")},
    ]

    register_payload = {
        "family": task_def["family"],
        "taskRoleArn": task_def["taskRoleArn"],
        "executionRoleArn": task_def["executionRoleArn"],
        "networkMode": task_def["networkMode"],
        "containerDefinitions": task_def["containerDefinitions"],
        "requiresCompatibilities": task_def["requiresCompatibilities"],
        "cpu": task_def["cpu"],
        "memory": task_def["memory"],
    }

    payload_path = os.path.join(os.environ.get("TEMP", "/tmp"), "ecs-task-register.json")
    with open(payload_path, "w", encoding="utf-8") as handle:
        json.dump(register_payload, handle)

    register = subprocess.run(
        [
            "aws",
            "ecs",
            "register-task-definition",
            "--cli-input-json",
            f"file://{payload_path}",
            "--region",
            REGION,
            "--output",
            "json",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    revision = json.loads(register.stdout)["taskDefinition"]["revision"]
    print(revision)
    return 0


if __name__ == "__main__":
    sys.exit(main())
