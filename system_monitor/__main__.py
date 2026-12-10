import cpu

def main():
    cpu.initialise_history()
    cpu.get_usage()
    cpu.get_usage()
    cpu.get_usage()
    cpu.get_usage()
    cpu.get_usage()
    print(cpu.get_history(length = 2, per_core=True))

if __name__ == '__main__':
    main()