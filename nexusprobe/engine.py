import concurrent.futures
import time

from .cli import receive_args
from .scanner import is_online, scan_port

# -p  single port
# -r range of user defined ports
# -f <n> first n ports
#


def run_engine():
    args = receive_args()
    # print(f"Scanning {args}")
    if not is_online(args.target):
        print(f"[ - ] Host {args.target} is not online")
        exit(0)

    # if not args.port and not args.range:

    if args.port:
        portargs = args.port.split(",")

        print(f"\n [ + ] Scanning {args.target} \n")
        tasks = [(args.target, port) for port in portargs]

        #        print(f"Port       |       status ")
        print(f"| Port      |       status |")
        print("|___________|______________|")

        with concurrent.futures.ThreadPoolExecutor() as executor:
            executor.map(scan_port, tasks)
    elif args.range:
        print(f"\n [ + ] Scanning {args.target} \n")
        start_port = int(args.range.split("-")[0])
        end_port = int(args.range.split("-")[1])
        if start_port > end_port:
            print(f"[ - ] Invalid range: {args.range}")
            return
        ports_range = range(start_port, end_port + 1)
        # print(ports_range)
        tasks = [(args.target, int(p)) for p in ports_range]

        #        print(f"Port       |       status ")
        print(f"| Port      |       status |")
        print("|___________|______________|")

        with concurrent.futures.ThreadPoolExecutor() as executor:
            executor.map(scan_port, tasks)
    elif args.all:
        print(f"\n [ + ] Scanning {args.target} \n")
        ports_range = range(1, 65536)
        tasks = [(args.target, p) for p in ports_range]
        print(f"|Port       |       status |")
        print("|___________|______________|")
        with concurrent.futures.ThreadPoolExecutor() as executor:
            # print(f"Scanning {args} : {tasks}")
            executor.map(scan_port, tasks)

    else:
        print(f"\n [ + ] Scanning {args.target} \n")
        ports_range = [
            21,
            22,
            23,
            25,
            53,
            80,
            110,
            139,
            143,
            443,
            445,
            465,
            587,
            993,
            995,
            1433,
            3306,
            3389,
            5432,
            6379,
            8080,
            8443,
            5000,
            5001,
            8088,
            17000,
            17001,
            25565,
            27015,
        ]
        tasks = [(args.target, p) for p in ports_range]

        #        print(f"Port       |       status ")
        print(f"| Port      |       status |")
        print("|___________|______________|")

        with concurrent.futures.ThreadPoolExecutor() as executor:
            executor.map(scan_port, tasks)


if __name__ == "__main__":
    run_engine()
