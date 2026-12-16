import sys
from math import gcd, isqrt
from os import listdir, makedirs

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)


def prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    r = isqrt(n)
    if r * r == n:
        sub = {}
        factor(r, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    if prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    out = {}
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        if p * p > n:
            out[n] = out.get(n, 0) + 1
        else:
            factor(n, out)
    total = 1
    for p, e in out.items():
        total *= p + 1 if e == 1 else (p ** (e + 1) - 1) // (p - 1)
    return total


try:
    names = sorted(listdir("/input"))
except OSError:
    names = []
data = open("/input/" + names[0], "rb").read() if names else sys.stdin.buffer.read()
nums = list(map(int, data.split()))
cache = {}
ans = []
for x in nums[1 : 1 + nums[0]] if nums else []:
    if x not in cache:
        cache[x] = sigma(x)
    ans.append(str(cache[x]))
text = "\n".join(ans) + "\n" if ans else ""
if names:
    makedirs("/output", exist_ok=True)
    open("/output/" + names[0].replace(".in", ".out"), "w").write(text)
else:
    sys.stdout.write(text)
