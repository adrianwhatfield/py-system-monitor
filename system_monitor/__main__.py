import cpu
import ram
import disk

import time
import sys

def main():
    cpu.initialise_history()

    try:
        while True: 
            print("CPU Usage")       
            cpu.get_usage()
            print(cpu.get_history(length = 5, per_core=False))

            print(" ")
            print("RAM Usage")
            print("Total:" + str(ram.get_total(format="gb")) + " GB")
            ram.get_percentage()
            print(ram.get_history(length = 5))

            print("Disk Usage")
            print(str(disk.get_percentage()) + "%")

            print("--------------------------------------------------")
            time.sleep(1)
    except KeyboardInterrupt:
        sys.exit()
    
if __name__ == '__main__':
    main()
