# Python Security Lab

This repository contains 7 Python programs I am using to practise basic Python concepts related to cybersecurity.

## Programs

1. `lab1_password_strength.py` - Checks the strength of a password.
2. `lab2_log_analyzer.py` - Counts errors, warnings and failed login attempts from `server.log`.
3. `lab3_malicious_input.py` - Checks input for some common SQL injection patterns.
4. `lab4_phishing_scanner.py` - Checks text for common phishing words and phrases.
5. `lab5_file_permissions.py` - Displays the permissions of a file or folder.
6. `lab6_safe_input.py` - Checks a PIN and allows up to three attempts.
7. `lab7_system_info.py` - Displays basic system and Python information.

## Requirements

- Python 3
- No extra Python libraries are needed.

## How to run

Open the repository folder in a terminal and run one program at a time.

Example:

```bash
python3 lab1_password_strength.py
```

Change the file name to run another program.

For Experiment 2, keep `server.log` in the same folder as the Python file.

## Note

These are simple practice programs. The SQL injection and phishing checks use basic keyword matching, so they are not complete security tools. The PIN in Experiment 6 is only for demonstration.
