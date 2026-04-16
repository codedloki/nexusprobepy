import errno
import socket
import subprocess


def is_online(host):
    """
    Check if the host is online by pinging it once.
    """
    response = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True)
    return response.returncode == 0


def scan_port(task):
    host, port = task

    try:
        # print(f"Scanning {host}:{port}")
        # print(f"[ + ] Scanning {host}")
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        sock.settimeout(1.5)
        print(f"Scanning {host}:{port}")
        result = sock.connect_ex((host, int(port)))

        if result == 0:
            data = sock.recv(1024)
            print("|           |              |")
            print(f"| {port}        |       Open   |")
            print("|___________|______________|")
            if not data:
                sock.close()
            sock.close()

        elif result in (errno.EAGAIN, errno.EALREADY, 115):
            print(f" {port}         |  Filtered")
            sock.close()

        elif result == errno.ECONNREFUSED:
            # print(f" {port}          |  Closed")
            sock.close()
    except KeyboardInterrupt as e:
        print("KeyboardInterrupt from user")
        print("Exiting...")
        exit(1)

    except socket.gaierror as e:
        print(f"Error: {e}")
        exit(1)

    except socket.timeout as e:
        print(f"Error:{port} {e}")
        exit(1)
