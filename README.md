# 🔥 PyFirewall
### Python-Based Linux Firewall Management System

PyFirewall is a Python-based Linux firewall management application designed to simplify firewall administration through programmatic interaction with UFW (Uncomplicated Firewall).

The project aims to provide a centralized interface for managing firewall rules, controlling network access, and monitoring firewall activity on Linux systems.

Built using Python, PyFirewall explores the integration of system administration, network security, and automation.

---

## 🎯 Project Objectives

- Simplify Linux firewall administration using Python.
- Automate firewall rule management.
- Provide programmatic control over UFW.
- Implement IP address and port-based traffic filtering.
- Develop network monitoring capabilities.
- Improve understanding of Linux networking and security.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| UFW | Linux firewall management |
| Subprocess | Execute Linux firewall commands |
| Pytest | Unit testing |
| SQLite | Database integration (planned) |
| PySide6 | Graphical interface (planned) |

## ✨ Features

### Currently Implemented

- Check firewall status.
- Retrieve existing firewall rules.
- Enable and disable UFW.
- Allow incoming TCP/UDP ports.
- Deny incoming TCP/UDP ports.
- Delete firewall rules.
- Validate port numbers and protocols.
- Handle command execution errors.

### Planned Features

- IP address allowlisting and blocking.
- CIDR-based network filtering.
- Firewall traffic monitoring.
- Network interface monitoring.
- Firewall activity logging.
- Security alerts and notifications.
- SQLite database integration.
- Graphical dashboard using PySide6.
- Firewall activity reports.

## 🏗️ Project Structure

```text
PyFirewall/
│
├── firewall/
│   ├── __init__.py
│   └── ufw_manager.py
│
├── tests/
│   └── test_ufw_manager.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Ubuntu Linux
- Python 3
- UFW
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/eranda555/PyFirewall.git
```

### 2. Navigate to the Project

```bash
cd PyFirewall
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Authenticate with Sudo

```bash
sudo -v
```

The application uses non-interactive sudo execution to communicate with UFW.

### 7. Run the Application

```bash
python3 main.py
```

## 🧪 Testing

PyFirewall uses Pytest for unit testing.

Run the tests from the project root:

```bash
python -m pytest -v
```

The tests use mocking to simulate firewall command execution without modifying the actual system firewall.

## 🔐 Security Considerations

- Firewall operations require administrative privileges.
- Input validation is implemented for port numbers and protocols.
- System commands are executed using Python's subprocess module.
- Non-interactive sudo execution prevents unexpected password prompts.
- Firewall changes should be performed carefully to avoid disrupting network connectivity.

**Note:** This project is intended for educational and authorized system administration purposes.

## 📚 Learning Outcomes

This project provides practical experience with:

- Linux system administration.
- Network security fundamentals.
- Firewall configuration and management.
- TCP/IP networking.
- Python automation.
- Object-oriented programming.
- Unit testing and software development practices.

## 🚀 Future Development

PyFirewall is an ongoing project. Future development will focus on expanding its network security capabilities, introducing real-time monitoring, and developing a graphical firewall management interface.

## 👨‍💻 Developer

**Eranda Vishwa**

GitHub: [@eranda555](https://github.com/eranda555)

---

⭐ If you find this project interesting, consider giving the repository a star!