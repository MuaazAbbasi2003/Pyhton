import shutil
from datetime import datetime
from pathlib import Path


def create_backup(source, destination, dry_run=False):

    source = Path(source).resolve()
    destination = Path(destination).resolve()

    if not source.is_dir():
        raise ValueError("Source directory does not exist")

    if destination == source or source in destination.parents:
        raise ValueError("Backup destination cannot be inside source")

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S_%f"
    )

    backup_name = destination / f"backup_{timestamp}"

    if dry_run:
        return f"Would create: {backup_name}.zip"

    destination.mkdir(parents=True, exist_ok=True)

    archive = shutil.make_archive(
        str(backup_name),
        "zip",
        root_dir=source
    )

    return archive