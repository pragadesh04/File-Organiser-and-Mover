# 📂 File Organiser and Mover

A simple yet powerful Python utility to **automatically organise and move files** based on their file types. Perfect for keeping your Downloads or any working directory clean and structured.

---

## ✨ Features

* Automatically categorises files (documents, images, videos, etc.)
* Customisable folder structure
* Runs silently in the background (optional)
* Lightweight and beginner‑friendly

---

## 🧰 Prerequisites

Make sure you have the following installed:

* **Python 3.8+**
* **Git** (optional, but recommended)
* **Windows OS** (for startup automation steps)

---

## 🚀 Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/pragadesh04/File-Organiser-and-Mover.git
```

---

### 2️⃣ Change into the Project Directory

```bash
cd File-Organiser-and-Mover
```

---

### 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

---

### 4️⃣ Install Required Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration (Optional)

### 5️⃣ Change Target Directory

You can customise which folder should be organised.

* Open `config.py`
* Modify the directory paths as needed

Example:

```python
BASE_DIR = "C:/Users/YourName/Downloads"
```

---

### 6️⃣ Use the Same Folder as the Script

If you want the organiser to work **within the same folder where the script is located**, simply set:

```python
BASE_DIR = Path(__file__).parent
```

---

## 🔁 Run Automatically on Startup (Windows)

Follow these steps to run the organiser silently in the background when Windows starts:

1. Create a shortcut with the following target:

   ```text
   repo_dir/venv/Scripts/pythonw.exe "repo_dir/main.py"
   ```

2. Press **Win + R**, type:

   ```text
   shell:startup
   ```

3. Paste the shortcut into the Startup folder

✅ The organiser will now run automatically on every system startup.

---

## ▶️ Run Manually

You can also run the script manually:

```bash
python main.py
```

---

## 📌 Notes

* `pythonw.exe` runs the script **without opening a terminal window**
* Ideal for background automation

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is licensed under the **MIT License**.

---

⭐ If you found this useful, don’t forget to **star the repository**!
