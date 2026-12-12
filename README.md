# 🛡️ File Integrity Monitor (FIM)

### GUJJU CYBERX | Cybersecurity Project | Python

A Python-based File Integrity Monitoring tool that uses SHA-256 hashing to detect unauthorized file changes.

## 📌 About the Project

File Integrity Monitor (FIM) is a cybersecurity tool designed to monitor files and identify changes in their integrity.

It creates a baseline of file hashes and compares the current file hashes against the stored baseline to detect:

- 🟢 New Files
- 🟡 Modified Files
- 🔴 Deleted Files

## 🚀 Features

- SHA-256 File Hashing
- Baseline Creation
- File Integrity Checking
- New File Detection
- Modified File Detection
- Deleted File Detection
- Security Event Logging
- JSON Report Generation
- Automated Unit Testing
- Command-Line Interface (CLI)

## 🛠️ Technologies Used

- Python 3
- Kali Linux
- SHA-256
- JSON
- Logging
- Unit Testing
- Git & GitHub

## 📂 Project Structure

```text
File-Integrity-Monitor/
│
├── data/
├── logs/
├── reports/
│   └── baseline.json
│
├── src/
│   ├── baseline.py
│   ├── hasher.py
│   ├── logger.py
│   ├── monitor.py
│   └── report.py
│
├── tests/
│   ├── test_hasher.py
│   └── test_monitor.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY

