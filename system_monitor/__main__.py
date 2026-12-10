import cpu
import sys

def main():
    cpu.initialise_history()

    try:
        while True:        
            cpu.get_usage()
            print(cpu.get_history(length = 10, per_core=True))
    except KeyboardInterrupt:
        sys.exit()
    
if __name__ == '__main__':
    main()