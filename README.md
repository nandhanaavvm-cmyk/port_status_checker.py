---

## 🌐 Task 2: Port Status Checker

### Description
A Python networking utility that checks whether a specific TCP port on a target host or IP address is **open** or **closed**. This demonstrates how network services listen for incoming connections and how basic port probing works.

### Key Features
* **Custom Target & Port Input:** Accepts any IPv4 address or domain hostname (defaults to `127.0.0.1` if left blank) and validates port numbers within the valid range (`1–65535`).
* **Timeout Handling:** Uses a configurable socket timeout (`1.5s`) so filtered or unresponsive ports do not hang the program.
* **Error Handling:** Safely handles invalid hostnames, non-numeric inputs, and socket errors.

### Prerequisites
* Python 3.x (uses only the built-in `socket` module — no external libraries required)

### How to Run
```bash
python port_status_checker.py
