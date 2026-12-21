#!/usr/bin/env python3


def solve(H: int, W: int, h: int, w: int) -> int:
    return (H - h) * (W - w)


def main():
    H, W = map(int, input().split())
    h, w = map(int, input().split())
    a = solve(H, W, h, w)
    print(a)


if __name__ == "__main__":
    main()
