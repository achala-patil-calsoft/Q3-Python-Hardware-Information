import platform
import socket
import subprocess

from host_info.host import HostInfo


class LinuxHost(HostInfo):

    def get_hardware_info(self):
        self.hostname = socket.gethostname()

        try:
            self.ip = socket.gethostbyname(self.hostname)
        except socket.gaierror:
            self.ip = "Unavailable"

        try:
            cpu_result = subprocess.run(
                ["lscpu"],
                capture_output=True,
                text=True
            )

            for line in cpu_result.stdout.splitlines():
                if line.startswith("Model name:"):
                    self.cpu = line.split(":", 1)[1].strip()
                    break

            if not self.cpu:
                self.cpu = platform.processor()

        except FileNotFoundError:
            self.cpu = platform.processor()

        try:
            memory_result = subprocess.run(
                ["free", "-h"],
                capture_output=True,
                text=True
            )

            for line in memory_result.stdout.splitlines():
                if line.startswith("Mem:"):
                    parts = line.split()
                    self.memory = parts[1]
                    break

            if not self.memory:
                self.memory = "Unavailable"

        except FileNotFoundError:
            self.memory = "Unavailable"

        try:
            disk_result = subprocess.run(
                ["df", "-h", "/"],
                capture_output=True,
                text=True
            )

            lines = disk_result.stdout.splitlines()

            if len(lines) >= 2:
                parts = lines[1].split()
                self.disk_size = parts[1]
            else:
                self.disk_size = "Unavailable"

        except FileNotFoundError:
            self.disk_size = "Unavailable"