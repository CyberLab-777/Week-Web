# Week-Web

## 1. Required software and dependencies

- Kali Linux
- Python 3
- Flask

```bash
sudo apt install python3 python3-flask -y
```

## 2. Running the project normally

```bash
cd "$HOME/Tools/CyberLab/Week-Web"
python3 weekweb.py
```

## 3. Creating the global launcher script

```bash
sudo nano /usr/local/bin/weekweb
```

Paste the following:

```bash
#!/bin/bash

PROJECT_DIR="$HOME/Tools/CyberLab/Week-Web"

cd "$PROJECT_DIR" || exit 1

exec python3 "$PROJECT_DIR/weekweb.py" "$@"
```

Save with Ctrl+O, Enter, then Ctrl+X.

## 4. Setting executable permissions

```bash
sudo chmod +x /usr/local/bin/weekweb
```

Run from any directory:

```bash
weekweb
```

## 5. Removing the global command in the future

```bash
sudo rm /usr/local/bin/weekweb
```
