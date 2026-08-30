# Q3 – Python Hardware Information

## 📌 Assignment Overview

This project is a Python-based system hardware information utility. It collects real-time hardware and system information from the operating system and displays the details in JSON format.

The project demonstrates Python Object-Oriented Programming (OOP), inheritance, abstraction, modules, packages, operating-system detection, and subprocess execution.

---

## 🎯 Objectives

The program collects and displays the following system information:

* Hostname
* Memory
* CPU
* IP Address
* Disk Size

The program supports:

* Windows
* Linux

---

## 🗂️ Project Structure

```text
Q3-Python/
│
├── host_info/
│   ├── __init__.py
│   ├── host.py
│   ├── linux_host.py
│   └── windows_host.py
│
└── main.py
```

---

## 🧩 Implementation

### HostInfo

`HostInfo` is the abstract parent class.

It contains the common attributes:

* `hostname`
* `memory`
* `cpu`
* `ip`
* `disk_size`

It also defines the abstract method:

```python
get_hardware_info()
```

and the common method:

```python
display_hardware_info()
```

which displays the collected information in JSON format.

### LinuxHost

`LinuxHost` inherits from `HostInfo` and provides the Linux-specific implementation of `get_hardware_info()`.

Linux system commands are executed using Python's `subprocess` module.

### WindowsHost

`WindowsHost` inherits from `HostInfo` and provides the Windows-specific implementation of `get_hardware_info()`.

Windows commands and PowerShell commands are used to collect CPU, memory, and disk information.

### main.py

The `main.py` file detects the current operating system using:

```python
platform.system()
```

It then creates the appropriate object:

* `WindowsHost` for Windows
* `LinuxHost` for Linux

The hardware information is collected and displayed as JSON.

---

## 🔄 Program Flow

```text
Start
  ↓
Detect Operating System
  ↓
 ┌───────────────┐
 │               │
Windows         Linux
 │               │
 ↓               ↓
WindowsHost    LinuxHost
 │               │
 └───────┬───────┘
         ↓
get_hardware_info()
         ↓
Collect system information
         ↓
Store information in attributes
         ↓
display_hardware_info()
         ↓
JSON Output
```

---

## 🛠️ Technologies Used

* Python 3
* Object-Oriented Programming
* Abstract Base Classes
* Inheritance
* Python Modules and Packages
* `subprocess`
* `platform`
* `socket`
* `json`

---

## ▶️ How to Run

### 1. Open the project directory

```bash
cd Q3-Python
```

### 2. Run the program

On Windows:

```bash
python main.py
```

or:

```bash
py main.py
```

---

## 📤 Sample Output

```json
{
    "hostname": "YOUR-COMPUTER-NAME",
    "memory": "16.00 GB",
    "cpu": "Your CPU Name",
    "ip": "192.168.1.10",
    "disk_size": "476.94 GB"
}
```

The values shown will vary depending on the system on which the program is executed.

---

## 📸 Screenshots

### Project Structure

![Project Structure](01-project-structure.png)

### HostInfo Class

![HostInfo Class](02-host-info-class.png)

### Windows Host Implementation

![Windows Host](03-windows-host.png)

### Program Output

![Program Output](04-output.png)

---

## 🧠 Concepts Demonstrated

1. Classes and Objects
2. Encapsulation
3. Abstraction
4. Inheritance
5. Polymorphism
6. Abstract Methods
7. Modules and Packages
8. Operating System Detection
9. Subprocess Execution
10. JSON Formatting

---

## ✅ Result

The program successfully detects the operating system, collects real-time system hardware information, and displays the information in a structured JSON format.
