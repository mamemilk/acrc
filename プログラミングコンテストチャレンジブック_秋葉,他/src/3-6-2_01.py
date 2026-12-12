# https://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=1132&lang=jp

# ある点(xi, yi)を単位円の円周上の一点とすると，別の点(xj, yj)が単位円に含まれるには，距離が 2 以下である必要がある．
# そのとき，点 i を中心とする単位円の円周上の点から見て，点 j が単位円に含まれるための角度の範囲を求めることができる．
# これを全ての点について計算し，角度の範囲をソートしてスイープすることで，単位円に含まれる点の最大数を求めることができる．
# 区間が ±π をまたぐ場合に備えて，2π ずらした複製も入れる．

from math import atan2, acos, sqrt, pi

def solve(pts):
    N = len(pts)
    best = 1
    two_pi = 2 * pi
    for i, (xi, yi) in enumerate(pts):
        ev = []
        for j, (xj, yj) in enumerate(pts):
            if j == i:
                continue
            dx = xj - xi
            dy = yj - yi
            d2 = dx * dx + dy * dy
            if d2 > 4.0:
                continue
            a = atan2(dy, dx)
            b = acos(sqrt(d2) / 2)
            s, e = a - b, a + b
            # 区間が ±π をまたぐ場合に備えて，2π ずらした複製も入れる．
            ev.append((s, 0))
            ev.append((e, 1))
            ev.append((s + two_pi, 0))
            ev.append((e + two_pi, 1))
        ev.sort()
        cnt = 1  # 点 i 自身
        for _, t in ev:
            if t == 0:
                cnt += 1
                if cnt > best:
                    best = cnt
            else:
                cnt -= 1
    return best

while True:
    n = int(input())
    if n == 0:
        break
    pts = [tuple(map(float, input().split())) for _ in range(n)]
    ans = solve(pts)
    print(ans)


