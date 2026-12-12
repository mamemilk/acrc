# https://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=2201
#
# 最適解はある2つの円(宝石の円とmを足した円の円集合)の共通接線とできる
# 
# 円を二つ選ぶ，共通接線を4個求める．それぞれの獲得個数を数える．で総当たりする．

import sys
from math import sqrt, hypot

EPS = 1e-7

def tangent_lines(c1, c2):
    x1, y1, r1 = c1
    x2, y2, r2 = c2
    dx, dy = x2 - x1, y2 - y1
    dist = hypot(dx, dy)
    if dist < EPS:
        return []
    ux, uy = dx / dist, dy / dist
    lines = []
    for s2 in (1, -1):  # +1: 外接線，-1: 内接線
        k = (r1 - s2 * r2) / dist
        if k * k > 1.0 + EPS:
            continue
        h = sqrt(max(0.0, 1.0 - k * k))
        for sgn in (1, -1):
            nx = k * ux - sgn * h * uy
            ny = k * uy + sgn * h * ux
            lines.append((nx, ny, nx * x1 + ny * y1 + r1))
    return lines


def solve(jewels):
    circles = []
    for x, y, r, m in jewels:
        circles.append((x, y, r))
        if m > 0:
            circles.append((x, y, r + m))

    best = 1
    for i, ci in enumerate(circles):
        for j, cj in enumerate(circles[i + 1:], i + 1):
            for nx, ny, c in tangent_lines(ci, cj):
                cnt = 0
                for x, y, r, m in jewels:
                    d = abs(nx * x + ny * y - c)
                    if r - EPS <= d <= r + m + EPS:
                        cnt += 1
                if cnt > best:
                    best = cnt
    return best


while True:
    n = int(input())
    if n == 0:
        break
    jewels = [tuple(map(int, input().split())) for _ in range(n)]
    ans = solve(jewels)
    print(ans)



