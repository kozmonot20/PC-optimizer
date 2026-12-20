# ⚡ PC Optimizer — Windows RAM and DNS Cleanup Tool

**PC Optimizer** is a lightweight, open-source system optimization tool for Windows computers. It helps reduce unnecessary memory (RAM) usage and clears the DNS cache to help reduce internet connection latency.

The package includes both a **ready-to-use setup wizard (`.exe`)** for users who want to install and run the tool directly, and the **Python source files (`.py`)** for anyone who wants to inspect or improve the code.

---

## ✨ Key Features

* **🧹 RAM Optimization:** Clears memory held unnecessarily in the background to improve system responsiveness.
* **🌐 DNS Cache Cleanup:** Resets the Windows DNS resolver cache to help resolve connection issues and page-loading delays.
* **🧙‍♂️ Custom Setup Wizard:** Install the program easily with `kurulum_sihirbazi.exe`, without requiring a Python installation.
* **🔍 Full Transparency:** The source code for all operations (`optimizer.py` and `kurulum_sihirbazi.py`) is openly available, so you can inspect exactly what runs in the background.

---

## 📂 Project Structure

```text
PC-optimizer/
├── kurulum_sihirbazi.exe   # Ready-to-use Windows installer
├── kurulum_sihirbazi.py    # Python source code for the setup wizard
├── optimizer.py            # Main RAM and DNS optimization application
└── LICENSE                 # GNU GPL-3.0 license file
```

---

## 🚀 Installation and Usage

### Method 1: Using the Setup Wizard (Recommended)
1. Download `kurulum_sihirbazi.exe` from the repository.
2. Run the file (running it **as Administrator** is recommended, as RAM and DNS cleanup operations require system privileges).
3. Follow the setup steps to install and launch the application.

### Method 2: Running from Python Source
If Python 3 is installed on your computer, you can run the source code directly:

```bash
git clone https://github.com/kozmonot20/PC-optimizer.git
cd PC-optimizer
python optimizer.py
```

---

## 🛡️ Security and Antivirus Note

* Since `.exe` files compiled with Python do not carry a digital signature certificate, **Windows Defender / SmartScreen** may sometimes display an *"Unknown publisher"* warning.
* This warning is normal. If you prefer not to use the `.exe` file, you can inspect `optimizer.py` and `kurulum_sihirbazi.py` and run them directly with Python.

---

## 📄 License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**. You may inspect and improve the code and redistribute it, provided it remains open source.
