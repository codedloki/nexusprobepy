import argparse
from .enums import outputformat
from . import __version__


def receive_args():
    parser = argparse.ArgumentParser(
        prog="nexusprobepy", description="Nexus ProbePy CLI", epilog="nexusprobepy"
    )


    parser.add_argument("-t", "--target", help="Target IP address or hostname")

    # =============================================================================================================
    #
    #                           Different scans
    #
    # =================================================================================================
    parser.add_argument("-p", "--port", help="Target port number")
    parser.add_argument("-a", "--all", action="store_true", help="Scan all ports")
    parser.add_argument("-r", "--range", help="Port range to scan")

    # ==============================================================================================================
    #
    #                           Save output to a file
    #
    # ================================================================================================================
    parser.add_argument("-f","--format",type=str,choices=[f.value for f in outputformat] ,help="Output in json or csv")
    parser.add_argument("-o", "--output", help="Output file path")


    #=================================================================================================================
    #
    #                       Specify no of threads to use
    #
    # ===============================================================================================================
    #

    parser.add_argument('-w','--workers',type=int,default=100,help="No of Threads to use")
    parser.add_argument('-T','--timeout',type=float,help="set time out for the scanner")

    #=====================================================================================================================
    #
    #
    #                           Version check
    #
    # =====================================================================================================================

#version check
    parser.add_argument(
        "-v", "--version", action="version", version=f"%(prog)s {__version__}"
    )
    args = parser.parse_args()

    if not args.target:
        parser.error("Target is required")

    if args.format and not args.output:
        parser.error("Output file path is required when using format")

    return args




if __name__ == "__main__":
    args = receive_args()
