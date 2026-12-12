# https://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=2327
#
# vx_i·t_i, vy_i·t_i − 4.9·t_i²
# Xに到着したときの，最小と最大のy座標を求めて，それが目標に入ってるかを判定する．


import sys

# 最小側
def min_reachable_ok(engines, x, y):
    # y >= vy*x/vx - 4.9*x^2/vx^2  <=>  10*y*vx^2 >= 10*vy*x*vx - 49*x^2
    return any(
        10 * y * vx * vx >= 10 * vy * x * vx - 49 * x * x for vx, vy in engines
    )

# 最大側
def max_height(engines, x):
    """x 座標 X に到達するときの最大高さを二分探索で求める．

    最適解は t_i = max(0, (vy_i - lam * vx_i) / 9.8) の形になる．
    Σ vx_i * t_i は lam について単調減少なので，これが X になる lamda を探す．

    Args:
        engines: (vx, vy) のリスト．
        x: 目標の x 座標．

    Returns:
        到達可能な高さの最大値．
    """
    g = 9.8

    def reach(lam):
        """乗数 lam のときの到達 x 座標 Σ vx_i * t_i を返す．"""
        s = 0.0
        for vx, vy in engines:
            t = (vy - lam * vx) / g
            if t > 0:
                s += vx * t
        return s

    # lam = hi では全エンジン t = 0（到達 0），lam = lo では必ず X を超える．
    lo = -1e4
    hi = max(vy / vx for vx, vy in engines)
    for _ in range(60):
        mid = (lo + hi) / 2
        if reach(mid) > x:
            lo = mid
        else:
            hi = mid

    best = 0.0
    for vx, vy in engines:
        t = (vy - hi * vx) / g
        if t > 0:
            best += vy * t - 4.9 * t * t
    return best


while True:
    n = int(input())
    if n == 0:
        break
    engines = [tuple(map(int, input().split())) for _ in range(n)]
    x, y = map(int, input().split())
    ok = min_reachable_ok(engines, x, y) and y <= max_height(engines, x) + 1e-7
    print("Yes" if ok else "No")
