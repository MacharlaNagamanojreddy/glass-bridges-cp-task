import random
import sys


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    tests = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    max_n = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    max_a = int(sys.argv[4]) if len(sys.argv) > 4 else 63

    random.seed(seed)
    print(tests)
    for _ in range(tests):
        n = random.randint(1, max_n)
        print(n)
        print(*[random.randint(0, max_a) for _ in range(n)])


if __name__ == "__main__":
    main()
