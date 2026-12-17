import os
import platform
import getpass
import sys


if __name__ == "__main__":
    print("OS         :", platform.system(), platform.release())
    print("Machine    :", platform.machine())
    print("Hostname   :", platform.node())
    print("User       :", getpass.getuser())
    print("Python     :", sys.version.split()[0])
    print("Current dir:", os.getcwd())
