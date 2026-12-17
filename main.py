import os
from math import gcd, isqrt

SMALL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
BASES_BIG = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Caller guarantees n > 47 and no prime factor <= 47.
    if n < 2152302898747:
        if n < 3215031751:
            if n < 9080191:
                bases = (31, 73) if n >= 1373653 else ((2, 3) if n >= 2047 else (2,))
            elif n < 25326001:
                bases = (2, 3, 5)
            else:
                bases = (2, 3, 5, 7)
        elif n < 4759123141:
            bases = (2, 7, 61)
        else:
            bases = (2, 3, 5, 7, 11)
    elif n < 3474749660383:
        bases = (2, 3, 5, 7, 11, 13, 17)
    else:
        bases = BASES_BIG
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    nm1 = n - 1
    for a in bases:
        if a >= n:
            a %= n
            if a == 0:
                continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def rho_plain(n, c):
    # Brent cycle search, gcd batched every 128 steps.
    while True:
        y = 2
        r = 1
        g = 1
        q = 1
        x = ys = 2
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
            if r > 1 << 22:
                break
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def packed_split(ns):
    # Pollard-Brent run simultaneously on the product of the group moduli.
    # The packed state reduced modulo a divisor of the product is exactly
    # the state for the remaining components, so solved components can be
    # dropped and the product shrunk mid-run. Returns {index: factor}.
    idx = list(range(len(ns)))
    res = {}
    c = 1
    while idx:
        big = 1
        for i in idx:
            big *= ns[i]
        y = 2 % big
        r = 1
        solved_any = False
        while idx and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % big
            k = 0
            while k < r and idx:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                q = 1
                for _ in range(lim):
                    y = (y * y + c) % big
                    q = q * (x - y) % big
                g = gcd(q, big)
                if g > 1:
                    remaining = []
                    for i in idx:
                        d = gcd(q, ns[i])
                        if d == 1:
                            remaining.append(i)
                        elif d < ns[i]:
                            res[i] = d
                            solved_any = True
                        else:
                            yy = ys % ns[i]
                            xx = x % ns[i]
                            found = 0
                            for _ in range(lim + 1):
                                yy = (yy * yy + c) % ns[i]
                                dd = gcd(xx - yy, ns[i])
                                if 1 < dd < ns[i]:
                                    found = dd
                                    break
                            if found:
                                res[i] = found
                                solved_any = True
                            else:
                                remaining.append(i)
                    if len(remaining) == len(idx):
                        # Degenerate polynomial for every remaining
                        # component: restart the group with a new c.
                        idx = remaining
                        k = r
                        r = 1 << 22
                        break
                    idx = remaining
                    if not idx:
                        break
                    big = 1
                    for i in idx:
                        big *= ns[i]
                    y %= big
                    x %= big
                k += 128
            r <<= 1
        if not idx:
            break
        if not solved_any:
            # Fall back to plain rho for whatever is left.
            for i in idx:
                res[i] = rho_plain(ns[i], c + 1)
            break
        c += 1
    return res


def factor_all(nums):
    factors = [[] for _ in nums]
    work = []
    for owner, n in enumerate(nums):
        if n == 1:
            continue
        tz = (n & -n).bit_length() - 1
        if tz:
            factors[owner].extend([2] * tz)
            n >>= tz
        for p in SMALL:
            if p * p > n:
                break
            while n % p == 0:
                factors[owner].append(p)
                n //= p
        if n > 1:
            work.append((owner, n))
    while work:
        composites = []
        nxt = []
        for owner, m in work:
            if m == 1:
                continue
            s = isqrt(m)
            if s * s == m:
                nxt.append((owner, s))
                nxt.append((owner, s))
            elif m <= 47 or is_prime(m):
                factors[owner].append(m)
            else:
                composites.append((owner, m))
        if composites:
            composites.sort(key=lambda t: -t[1].bit_length())
            for start in range(0, len(composites), 8):
                group = composites[start:start + 8]
                ns = [m for _, m in group]
                if len(ns) == 1:
                    splits = {0: rho_plain(ns[0], 1)}
                else:
                    splits = packed_split(ns)
                for j, (owner, m) in enumerate(group):
                    d = splits[j]
                    nxt.append((owner, d))
                    nxt.append((owner, m // d))
        work = nxt
    lines = []
    for fac in factors:
        fac.sort()
        lines.append(" ".join(map(str, fac)))
    return lines


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    count = nums[0] if nums else 0
    nums = nums[1:1 + count]
    # Deduplicate identical inputs, keeping order.
    seen = {}
    uniq = []
    for n in nums:
        if n not in seen:
            seen[n] = len(uniq)
            uniq.append(n)
    uniq_lines = factor_all(uniq)
    out = chr(10).join(uniq_lines[seen[n]] for n in nums)
    if out:
        out += chr(10)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(out)


main()
