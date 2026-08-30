import platform
import socket
import subprocess

from host_info.host import HostInfo


class WindowsHost(HostInfo):

    def get_hardware_info(self):
        self.hostname = socket.gethostname()

        try:
            self.ip = socket.gethostbyname(self.hostname)
        except socket.gaierror:
            self.ip = "Unavailable"

        try:
            cpu_result = subprocess.run(
                ["wmic", "cpu", "get", "name"],
                capture_output=True,
                text=True
            )

            cpu_lines = [
                line.strip()
                for line in cpu_result.stdout.splitlines()
                if line.strip() and line.strip().lower() != "name"
            ]

            self.cpu = cpu_lines[0] if cpu_lines else platform.processor()

        except FileNotFoundError:
            self.cpu = platform.processor()

        try:
            memory_result = subprocess.run(
                [
                    "powershell",
                    "-Command",
                    "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"
                ],
                capture_output=True,
                text=True
            )

            memory_bytes = int(memory_result.stdout.strip())
            self.memory = f"{memory_bytes / (1024 ** 3):.2f} GB"

        except (ValueError, FileNotFoundError):
            self.memory = "Unavailable"

        try:
            disk_result = subprocess.run(
                [
                    "powershell",
                    "-Command",
                    "(Get-CimInstance Win32_LogicalDisk -Filter \"DeviceID='C:'\").Size"
                ],
                capture_output=True,
                text=True
            )

            disk_bytes = int(disk_result.stdout.strip())
            self.disk_size = f"{disk_bytes / (1024 ** 3):.2f} GB"

        except (ValueError, FileNotFoundError):
            self.disk_size = "Unavailable"