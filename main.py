from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import time

from organiser import move_file
from config import BASE_DIR, SKIP_FOLDERS

class DownloadsHandler(FileSystemEventHandler):

    def on_created(self, event):
        self._handle(event)

    def on_modified(self, event):
        self._handle(event)

    def _handle(self, event):
        path = Path(event.src_path)
        if event.is_directory:
            return
        if path.parent != BASE_DIR:
            return
        if path.parent.name in SKIP_FOLDERS:
            return

        move_file(path)

def organise_existing_files():
    print(BASE_DIR.iterdir())
    for item in BASE_DIR.iterdir():
        move_file(item)


def start_watching():
    organise_existing_files()
    observer = Observer()
    observer.schedule(
        DownloadsHandler(),
        path=str(BASE_DIR),
        recursive=False
    )
    observer.start()

    print("📂 Watching Downloads folder...")

    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()

if __name__ == "__main__":
    start_watching()
