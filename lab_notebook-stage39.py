# === Stage 39: Ротация резервных копий ===
# Project: LabNotebook
import os
import time
import shutil
import glob
import re

MAX_BACKUPS = 5
DATA_FILE = "labnotebook_data.json"


def rotate_backups(directory, max_backups):
    """Keep only the last `max_backups` rotated copies inside `directory`.
    Older copies are removed. The directory is created if missing."""
    os.makedirs(directory, exist_ok=True)
    backups = [f for f in os.listdir(directory) if f.startswith(DATA_FILE + ".")]
    backups.sort(key=lambda f: _parse_timestamp(f), reverse=True)
    for old in backups[max_backups:]:
        os.remove(os.path.join(directory, old))


def _parse_timestamp(filename):
    """Extract the numeric timestamp embedded in a backup filename."""
    match = re.search(r"(\d+)", filename)
    return int(match.group(1)) if match else 0


def create_backup(source, backup_dir, timestamp=None):
    """Create a single timestamped copy of `source` inside `backup_dir`.
    Returns the path of the created file, or None on failure."""
    if timestamp is None:
        timestamp = int(time.time() * 1000)
    filename = f"{DATA_FILE}.{timestamp}.bak"
    target = os.path.join(backup_dir, filename)
    try:
        shutil.copy2(source, target)
        return target
    except OSError:
        return None


def prune_backups(backup_dir, max_backups=MAX_BACKUPS):
    """Remove all backup files older than the last `max_backups` copies."""
    rotate_backups(backup_dir, max_backups)
