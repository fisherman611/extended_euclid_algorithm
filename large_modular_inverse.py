def extended_euclid(a, b):
    if b == 0:
        return a, 1, 0
    else:
        d_prime, x_prime, y_prime = extended_euclid(b, a % b)
        d = d_prime
        x = y_prime
        y = x_prime - (a // b) * y_prime
        return d, x, y


def mod_inv(a, n):
    d, x, y = extended_euclid(a, n)
    if d != 1:
        raise ValueError(f"The modular inverse of {a} modulo {n} does not exist.")
    else:
        return x % n


# Given values:
a = 340282366920938463463374607431768211457  # 2^128 + 1
n = 6277101735386680763835789423207666416102355444464034512896  # near 2^192

b = mod_inv(a, n)
print("Modular inverse of a mod n:")
print(b)