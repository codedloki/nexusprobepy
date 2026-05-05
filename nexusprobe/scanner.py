import errno
import socket
import subprocess


def is_online(host):
    """
    Check if the host is online by pinging it once.
    """
    response = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True)
    return response.returncode == 0

# ================================================================================================================#
#
#                                       Service Detection
#
# =================================================================================================================#

def get_service_detection(sock,port,timeout=1.5):
    """
    Active Service Detection
    """
    try:
        sock.settimeout(timeout)


        if port in [80,8080,443]:
            try:
                sock.send(b"GET / HTTP/1.1\r\nHost:test \r\n\r\n")

                response = sock.recv(1024).decode(errors='ignore').strip()


                if "Server:" in response:
                    for line in response.split("\r\n"):
                        if line.startswith("Server:"):
                            return line.split("Server:")[1].strip()
                    return "HTTP Service"


            except:
                return "HTTP SERVICE (NO RESPONSE)"

        if port in [22,2222]:
            banner = sock.recv(1024).decode(errors='ignore').strip()
            if banner:
                return banner
            return "SSH Service"

        if port in [21,2121]:
            banner = sock.recv(1024).decode(errors='ignore').strip()
            if "ready" in banner.lower() or 'welcome' in banner.lower():
                sock.send(b"FEAT\r\n")

                syst_response = sock.recv(1024).decode(errors="ignore").strip()
                security = " (Supports TLS/SSL)" if "AUTH TLS" in syst_response else ""
                if "ja-JP" in syst_response and "zh-CN" in syst_response:
                    print("true")
                    return f"FTP Service [FileZilla Server]{security}"
                print(f"Syst resp : {syst_response}")
            print(f"Banner : {banner}")
            return "FTP Service"

        if port in [53,5353]:
            sock.send(b"\x00\x06\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x07version\x04bind\x00\x00\x10\x00\x03")
            res = sock.recv(1024).decode(errors='ignore').strip()
            if res:
                print(f"Response:{res}")
            return "DNS Service"

        else:
            banner = sock.recv(1024).decode(errors='ignore').strip()

            if banner:
                if banner.startswith("220"):
                    return f"FTP {banner}"
                else:
                    return banner


    except:
        return "Unknown  Service"
#======================================================================================================================#
#
#                                   Port Scan code
#
# =====================================================================================================================#

def scan_port(task):
    host, port = task

    try:
        # print(f"Scanning {host}:{port}")
        # print(f"[ + ] Scanning {host}")
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        sock.settimeout(1.5)
        # print(f"Scanning {host}:{port}")
        result = sock.connect_ex((host, int(port)))

        if result == 0:
            # data = sock.recv(1024).decode().strip()
            service = get_service_detection(sock, port)
            # print(data)
            # print(f"[ + ] {port} open - {service}")
            return {"port": port, "status": "open", "service": service}
            sock.close()

        elif result in (errno.EAGAIN, errno.EALREADY, 115):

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
        exit(1)
