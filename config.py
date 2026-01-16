from pathlib import Path

BASE_DIR = Path(r"C:\Users\PTG\Downloads")
DEST_DIR = Path(r"D:\Downloads")

EXTENSION_MAP = {
    "documents": {
        "html", "txt", "pdf", "doc", "docx", "rtf", "odt",
        "xls", "xlsx", "csv", "ppt", "pptx", "md", "json", "xml"
    },
    "images": {
        "psd", "jpg", "jpeg", "png", "gif", "bmp",
        "tiff", "tif", "webp", "svg", "heic"
    },
    "videos": {
        "mp4", "mov", "avi", "mkv", "webm",
        "flv", "wmv", "mpeg", "mpg", "3gp"
    },
    "programs": {"exe", "msi", "torrent"},
    "archives": {"zip", "7z", "rar"},
}

SKIP_EXTENSIONS = {".tmp", ".crdownload", ".part"}
SKIP_FOLDERS = set(EXTENSION_MAP.keys()) | {"TemporaryFolder"}
