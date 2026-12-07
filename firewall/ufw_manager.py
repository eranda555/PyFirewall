import subprocess
import re


class UFWManager:

    def __init__(self):
        self.command = ["sudo", "-n", "ufw"]

    def _run(self, arguments):

        command = self.command + arguments

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=15
            )

            if result.returncode != 0:
                return {
                    "success": False,
                    "output": result.stderr.strip()
                }

            return {
                "success": True,
                "output": result.stdout.strip()
            }

        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "output": "Command timed out"
            }

        except FileNotFoundError:
            return {
                "success": False,
                "output": "UFW command not found"
            }

    def get_status(self):

        return self._run(["status", "verbose"])

    def get_rules(self):

        return self._run(["status", "numbered"])

    def enable_firewall(self):

        return self._run(["--force", "enable"])

    def disable_firewall(self):

        return self._run(["--force", "disable"])

    def allow_port(self, port, protocol="tcp"):

        if not self._validate_port(port):
            return {
                "success": False,
                "output": "Invalid port number"
            }

        if protocol not in ("tcp", "udp"):
            return {
                "success": False,
                "output": "Invalid protocol"
            }

        return self._run([
            "allow",
            f"{port}/{protocol}"
        ])

    def deny_port(self, port, protocol="tcp"):

        if not self._validate_port(port):
            return {
                "success": False,
                "output": "Invalid port number"
            }

        if protocol not in ("tcp", "udp"):
            return {
                "success": False,
                "output": "Invalid protocol"
            }

        return self._run([
            "deny",
            f"{port}/{protocol}"
        ])

    def delete_rule(self, action, port, protocol="tcp"):

        if action not in ("allow", "deny"):
            return {
                "success": False,
                "output": "Invalid action"
            }

        if not self._validate_port(port):
            return {
                "success": False,
                "output": "Invalid port number"
            }

        if protocol not in ("tcp", "udp"):
            return {
                "success": False,
                "output": "Invalid protocol"
            }

        return self._run([
            "delete",
            action,
            f"{port}/{protocol}"
        ])

    @staticmethod
    def _validate_port(port):

        try:
            port = int(port)
            return 1 <= port <= 65535

        except (ValueError, TypeError):
            return False