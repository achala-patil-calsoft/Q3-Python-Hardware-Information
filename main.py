import platform

from host_info.linux_host import LinuxHost
from host_info.windows_host import WindowsHost


def main():
    operating_system = platform.system()

    if operating_system == "Windows":
        host = WindowsHost()

    elif operating_system == "Linux":
        host = LinuxHost()

    else:
        print(f"Unsupported operating system: {operating_system}")
        return

    host.get_hardware_info()
    host.display_hardware_info()


if __name__ == "__main__":
    main()