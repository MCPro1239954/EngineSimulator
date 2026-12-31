import sys

def main(argc: int, argv: list[str]) -> int:
    print("Hello world!")
    return 0

if __name__ != "__main__":
    raise Exception("Can't run this file as a module!")
else:
    sys.exit(main(len(sys.argv[1:]), sys.argv[1:]))