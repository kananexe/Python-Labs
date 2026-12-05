import sys
import numpy as np


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    values = list(map(int, data[1 : 1 + n]))
    arr = np.array(values, dtype=int)

    maximum = int(np.max(arr))
    minimum = int(np.min(arr))
    mean_val = float(np.mean(arr))
    odd_index_elements = arr[1::2]
    plus_five = arr + 5

    print(f"Max: {maximum}")
    print(f"Min: {minimum}")
    print(f"Mean: {mean_val:.2f}")
    print("Elements at odd indices:", *odd_index_elements)
    print("Array + 5:", *plus_five)


if __name__ == "__main__":
    main()