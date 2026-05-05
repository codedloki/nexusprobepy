import concurrent.futures
from socket import timeout
import time
from .export import export_to_csv,export_to_json

from .cli import receive_args
from .scanner import is_online, scan_port
from tqdm import tqdm
# -p  single port
# -r range of user defined ports
# -f <n> first n ports
#


def run_engine():
    args = receive_args()
    outputs = []
    # print(f"Scanning {args}")


    try:
        if not is_online(args.target):
            print(f"[ - ] Host {args.target} is not online")
            exit(0)

        # if not args.port and not args.range:

        if args.port:
            portargs = args.port.split(",")

            print(f"\n [ + ] Scanning {args.target} \n")


            tasks = [(args.target, port) for port in portargs]

            print(len(tasks))

            #        print(f"Port       |       status ")









        elif args.range:

            start_port = int(args.range.split("-")[0])
            end_port = int(args.range.split("-")[1])
            if start_port > end_port:
                print(f"[ - ] Invalid range: {args.range}")
                return
            ports_range = range(start_port, end_port + 1)
            # print(ports_range)
            tasks = [(args.target, int(p)) for p in ports_range]

            #        print(f"Port       |       status ")



        elif args.all:

            ports_range = range(1, 65536)
            tasks = [(args.target, p) for p in ports_range]


        else:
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
            tasks = [(args.target, p,args.timeout) for p in ports_range]

            #        print(f"Port       |       status ")



        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
                    # executor is responsible for execurting a process on thread and submist function of executor makes the process run in backgroubd
                    futures = [executor.submit(scan_port,task) for task in tasks]

                    for future in tqdm(concurrent.futures.as_completed(futures),total=len(tasks),unit="ports"):
                        result = future.result()
                        if result:

                            outputs.append(result)

        if args.format and args.output:
            if args.format.lower() == "csv":
                export_to_csv(filename=args.output, data=outputs)
            elif args.format.lower() == "json":
                export_to_json(filename=args.output, data=outputs)
            else:
                print(f"Unsupported format: {args.format}")
        else:
            pass

    except Exception as e :
        print(f"Expection occured : {str(e)} ")



if __name__ == "__main__":
    run_engine()
