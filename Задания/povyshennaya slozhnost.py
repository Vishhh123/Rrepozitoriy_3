#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
import sys

EPS = 1e-10

if __name__ == '__main__':
    x = float(input("Введите значение x: "))

    a = x
    S = a
    k = 1

    while math.fabs(a) > EPS:
        a *= -x * x * (2 * k - 1) / ((2 * k + 1) ** 2 * (2 * k))
        S += a
        k += 1

    print(f"Si({x}) = {S}")










