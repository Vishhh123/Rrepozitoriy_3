#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math


if __name__ == "__main__":
    x = float(input("Введите x: "))
    eps = 1e-10

    resultat = x
    n = 1
    a = -(x ** 3) / 6
    result = a

    while abs(a) > eps:
        a = a * (-x * x) / ((2 * n) * (2 * n + 1) * (2 * n + 2))
        result = a + result
        n += 1

    print(f"Sin({x}) = {resultat + result}")





