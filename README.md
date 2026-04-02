# 🌑 ShadowNmap

> ⚡ A lightweight, hacker-style Nmap automation tool for bug bounty reconnaissance
> Built by **ShadowHunter**

---

## 🚀 Overview

**ShedowNmap** is a Python-based automation tool designed to simplify and speed up Nmap scanning during bug bounty reconnaissance.

It allows you to:

* Scan multiple targets from a file
* Choose different scan modes
* Automatically log results
* Handle timeouts gracefully
* Track progress with a live progress bar

---

## ✨ Features

* 🎯 Multiple scan modes (Fast / Version / Full)
* 📊 Live progress bar (tqdm)
* ⏱️ Timeout handling per host
* 📁 Single output log file
* 🎨 Hacker-style CLI interface (banner + colors)
* 🔁 Sequential and stable scanning
* 🧠 Clean target parsing (removes empty lines)

---

## 📦 Requirements

* Python 3.10+
* Nmap installed

### Install dependencies:

```bash
pip install colorama tqdm
```

---

## ⚙️ Installation

```bash
git clone https://github.com/jillraiyani/ShedowNmap.git
cd ShedowNmap
```

---

## 🧪 Usage

```bash
python3 ShedowNmap.py
```

---

### 📌 Input

* Provide a `.txt` file containing targets:

Example:

```text
example.com
api.example.com
test.example.com
```

---

### 🔧 Scan Modes

| Option | Description               |
| ------ | ------------------------- |
| 1      | Fast Scan (`-F`)          |
| 2      | Version Detection (`-sV`) |
| 3      | Full Port Scan (`-p-`)    |

---

### ⏱️ Timeout

* You can set timeout per host (recommended: `60–120 seconds`)

---

## 📄 Output

* Results are saved in:

```bash
full_nmap_scan.txt
```

* Each target is logged with clear separation:

```text
========== SCAN OF example.com ==========
<scan results>
```

---

## 🧠 How It Works

* Reads targets from file
* Cleans input list
* Applies selected scan mode
* Runs Nmap using subprocess
* Logs output to file
* Displays progress using tqdm

---

## ⚠️ Important Notes

* Uses `-Pn` to bypass host discovery (useful for CDN/WAF targets)
* Designed for **web reconnaissance**, not deep network auditing
* Some targets may block or filter scans

---

## 🔥 Future Improvements

* [ ] Resume scan feature
* [ ] Output per target file
* [ ] CLI arguments support (argparse)
* [ ] Integration with httpx / nuclei
* [ ] Parallel scanning option
* [ ] Scan summary report

---

## 👨‍💻 Author

**ShadowHunter**

* GitHub: https://github.com/jillraiyani

---

## ⚠️ Disclaimer

This tool is for **educational and authorized security testing only**.
Do not use it against systems without proper permission.

---

## ⭐ Support

If you found this useful:

* ⭐ Star the repo
* 🍴 Fork it
* 🧠 Improve it

---

💀 *Happy Hunting*

