# Python Security Lab: 7 Programs

Seven beginner-friendly Python exercises for cybersecurity fundamentals.

## Requirements
- Python 3.8 or later
- No third-party packages are required

## Run a program
Open a terminal in this folder and run, for example:

```bash
python lab1_password_strength.py
```

On some systems, use `python3` instead of `python`. Run the other files by replacing the filename with the experiment you want.

## Experiments
1. `lab1_password_strength.py` — rates a password using five basic checks.
2. `lab2_log_analyzer.py` — counts ERROR, WARNING and FAILED LOGIN entries in `server.log`.
3. `lab3_malicious_input.py` — demonstrates simple SQL-injection keyword detection.
4. `lab4_phishing_scanner.py` — flags common phishing phrases in pasted email text.
5. `lab5_file_permissions.py` — displays permissions for a path on the computer running the script.
6. `lab6_safe_input.py` — demonstrates numeric PIN validation and a three-attempt limit (demo PIN: `4321`).
7. `lab7_system_info.py` — displays basic operating-system and Python environment information.

## Notes and limitations
- `server.log` is sample data for Experiment 2. Keep it in the same folder when running that program.
- The SQL-injection and phishing exercises use simple keyword rules for learning. They are not complete security filters and can produce false positives or miss attacks.
- The PIN is hard-coded for demonstration only. Do not use this pattern for real authentication.
- Run file-permission checks only on files you own or are authorised to inspect.
- The system-information script prints details about the computer where it is executed.

Use these programs only on systems and data you own or are permitted to test.

## Run each experiment separately in GitHub Codespaces

1. Open this repository and choose **Code → Codespaces → Create codespace on main**.
2. In the Codespace editor, open one file from the Explorer, such as `lab1_password_strength.py`.
3. If prompted, install the recommended Microsoft Python extension.
4. Click the **Run Python File** play button in the editor's top-right corner. Alternatively, right-click the file and choose **Run Python File in Terminal**.
5. The program runs by itself in the integrated **Terminal** panel. Type any requested input there and press Enter.
6. To run another experiment, open its `.py` file and click Run again. Only the currently open Python file is run.

The `.vscode/launch.json` configuration also provides **Run current Python file (in Terminal)** in the Run and Debug view. It runs the active file in the integrated terminal so interactive `input()` prompts work.

**Note:** The VS Code Python extension displays interactive program output in the Terminal panel, not the Output panel. The Output panel is intended for extension and log messages. See the [VS Code Python run guide](https://code.visualstudio.com/docs/python/run).


## Interactive Lab Manual

Open [`index.html`](index.html) in the Codespace browser preview to view the seven-program interactive lab manual. Each experiment includes its code, flow, explanation, sample input, and a browser-based Run demonstration. The downloadable `.py` files are the actual Python scripts; run them individually in the Codespace terminal for real Python execution.
