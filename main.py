import glob, os


def main():
    os.makedirs('/output', exist_ok=True)
    for path in glob.glob('/input/*.in'):
        with open(path) as f:
            tokens = f.read().split()
        total = sum(int(t) ** 2 for t in tokens if int(t) % 2 == 0)
        out = os.path.join('/output', os.path.splitext(os.path.basename(path))[0] + '.out')
        with open(out, 'w') as f:
            f.write(str(total) + '\n')


if __name__ == '__main__':
    main()
