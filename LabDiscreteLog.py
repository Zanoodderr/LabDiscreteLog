from math import isqrt


def discrete_log(g, h, q):
    m = isqrt(q - 2) + 1

    baby_steps = {}
    value = pow(g, 2, q)

    # Baby steps
    for j in range(2, m + 2):
        baby_steps.setdefault(value, j)
        value = value * g % q

    # Calculate the modular inverse of g^m
    factor = pow(pow(g, m, q), q - 2, q)

    value = h

    # Giant steps
    for i in range(m):
        if value in baby_steps:
            x = i * m + baby_steps[value]

            if x < q - 1:
                return x

        value = value * factor % q

    return None


g, h, q = map(int, input().split())

print(discrete_log(g, h, q))