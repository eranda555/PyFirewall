# PyFirewall

A Python-based Linux firewall management application that provides an interactive terminal interface for managing UFW (Uncomplicated Firewall), validating IP addresses, and calculating IPv4 subnet details.

## Features

### 1. Firewall Management
- View firewall status.
- Display existing firewall rules.
- Enable and disable UFW.
- Allow or deny ports.
- Delete port rules.
- Allow or deny individual IP addresses.
- Allow or deny network ranges.
- Delete firewall rules by rule number.

### 2. IP Address Management
- Validate IPv4 addresses.
- Validate IPv6 addresses.
- Validate network addresses.
- Identify IP address versions.

### 3. Subnet Calculator
- Calculate network addresses.
- Calculate broadcast addresses.
- Identify subnet masks.
- Identify CIDR prefixes.
- Calculate total IP addresses.
- Calculate usable host addresses.
- Identify the first and last usable host addresses.

### 4. Interactive CLI
- Menu-driven terminal interface.
- User input validation.
- Operation status messages.
- Confirmation before selected destructive operations.

## Technologies Used

- Python 3
- UFW (Uncomplicated Firewall)
- Linux / Ubuntu
- Python `ipaddress` module
- Python `subprocess` module
- Pytest

## Project Structure

```text
PyFirewall/
│
├── firewall/
│   ├── __init__.py
│   ├── ip_manager.py
│   └── ufw_manager.py
│
├── tests/
│   ├── test_ip_manager.py
│   └── test_ufw_manager.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Ubuntu or another compatible Linux distribution.
- Python 3.
- UFW installed.
- pip.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/eranda555/PyFirewall.git
```

### 2. Navigate to the project directory

```bash
cd PyFirewall
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start PyFirewall using:

```bash
python3 main.py
```

The interactive menu provides options for firewall management, IP validation, and subnet calculations.

## Running Tests

Run the complete test suite:

```bash
python3 -m pytest -v
```

The project includes automated tests for IP management and UFW management.

## Security Considerations

PyFirewall executes UFW commands through `sudo -n`.

This requires suitable non-interactive authorization for the commands to work. Without it, firewall operations will return an error rather than prompting for a password.

Do not configure unrestricted passwordless sudo. Use a carefully restricted privileged helper or an appropriate authentication mechanism before enabling firewall-management operations.

Firewall changes can affect network connectivity. Review rules carefully before applying or deleting them.

## Author

Developed as a Python-based Linux firewall management project.

## License

This project is available for educational and personal use.