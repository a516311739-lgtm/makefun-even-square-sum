import glob
import os


def sum_even_squares(n):
    m = n // 2
    return 4 * m * (m + 1) * (2 * m + 1) // 6


def main():
    os.makedirs('/output', exist_ok=True)
    for path in glob.glob('/input/*.in'):
        with open(path) as f:
            n = int(f.read().strip())
        m = n // 2
        result = 4 * m * (m + 1) * (2 * m + 1) // 6
        out = os.path.join('/output', os.path.splitext(os.path.basename(path))[0] + '.out')
        with open(out, 'w') as f:
            f.write(str(result) + '\n')


if __name__ == '__main__':
    main()
