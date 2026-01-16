# 📂 File Organiser and Mover

A simple yet powerful **Python automation tool** that helps you **organise, categorise, and move files automatically** based on their file extensions. Ideal for keeping folders like **Downloads** clean and structured.

---

## ✨ Features

* 🔄 Automatically organises files by type (documents, images, videos, etc.)
* 📁 Moves files into well-structured folders
* ⚙️ Fully configurable via `config.py`
* 🖥️ Runs locally with minimal setup
* 🧩 Easy to extend with new file categories

---

## 🧰 Prerequisites

Before getting started, make sure you have:

* 🐍 **Python 3.8 or above** installed
* 📦 **pip** (Python package manager)
* 💻 A basic understanding of Python (helpful but not required)

---

## 🚀 Installation Guide

Follow these steps to set up the project on your local machine:

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/pragadesh04/File-Organiser-and-Mover.git
```

---

### 2️⃣ Navigate to the Project Directory

```bash
cd File-Organiser-and-Mover
```

---

### 3️⃣ Install Dependencies

Install all required Python packages using:

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration (Optional but Recommended)

### 🔧 Custom Directory Setup

You can customise which directory the organiser monitors and where files are moved.

1. Open the `config.py` file
2. Update the directory paths as needed:

   * **Source directory** (e.g., Downloads)
   * **Destination directory** (where organised files go)

```python
BASE_DIR = "path/to/source/folder"
DEST_DIR = "path/to/destination/folder"
```

---

### 📂 Use Same Folder for Organisation (Optional)

If you want to organise files **within the same folder**:

* Set both `BASE_DIR` and `DEST_DIR` to the same path in `config.py`
* The organiser will neatly arrange files into subfolders inside that directory

---

## ▶️ Running the Organiser

Once configured, simply run the main script:

```bash
python main.py
```

The script will scan the directory and automatically organise files based on their extensions.

---

## 🗂️ Example Folder Structure

```
Downloads/
│── Documents/
│── Images/
│── Videos/
│── Audio/
│── Archives/
│── Others/
```

---

## 🧩 Extending File Categories

You can easily add new file types by editing the `EXTENSION_MAP` in `config.py`:

```python
EXTENSION_MAP = {
    "documents": ["pdf", "docx", "txt"],
    "images": ["jpg", "png", "jpeg"],
    "videos": ["mp4", "mkv"],
}
```

---

## 🤝 Contributing

Contributions are welcome! 🎉

* Fork the repository
* Create a new branch
* Make your changes
* Submit a pull request

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👤 Author

**Pragadesh**
🔗 GitHub: [pragadesh04](https://github.com/pragadesh04)

---

⭐ If you find this project useful, don’t forget to **star the repository**!
