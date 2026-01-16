import shutil
import time
from pathlib import Path
from config import EXTENSION_MAP, BASE_DIR, DEST_DIR


def get_category(file: Path) -> str:
    ext = file.suffix.lower().lstrip(".")
    for category, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return category
    return "others"


def wait_until_complete(file: Path, timeout=15):
    last_size = -1
    for _ in range(timeout):
        if not file.exists():
            return False

        size = file.stat().st_size
        if size == last_size:
            return True

        last_size = size
        time.sleep(1)

    return False


def move_file(file: Path):
    # 1️⃣ Ignore anything outside BASE_DIR
    if file.parent != BASE_DIR:
        return

    # 2️⃣ Ignore directories
    if not file.is_file():
        return

    # 3️⃣ Ignore temp / partial download files
    if file.suffix.lower() in {".tmp", ".crdownload", ".part"}:
        return

    # 4️⃣ Wait until download completes
    if not wait_until_complete(file):
        print(f"Skipped (unstable): {file.name}")
        return

    print(f"Moving file -> {file}")

    category = get_category(file)
    destination = DEST_DIR / category / file.name
    destination.parent.mkdir(parents=True, exist_ok=True)

    # 5️⃣ Safe move with retry
    for attempt in range(3):
        try:
            shutil.move(str(file), str(destination))
            print(f"Moved → {destination}")
            return
        except FileNotFoundError:
            time.sleep(1)

    print(f"Failed to move → {file.name}")
