def extended_euclid_table(a, b, rows):
    if b == 0:
        d, x, y = a, 1, 0
        q_str = '-' # No division occurs when b is 0
        rows.insert(0, [a, b, q_str, d, x, y])
        return d, x, y
    else:
        d_prime, x_prime, y_prime = extended_euclid_table(b, a % b, rows)
        q = a // b
        d = d_prime
        x = y_prime
        y = x_prime - q * y_prime
        rows.insert(0, [a, b, q, d, x, y])
        return d, x, y
    
def print_table(rows):
    # Print the table header
    header = f"{'a':>5} {'b':>5} {'[a/b]':>6} {'d':>5} {'x':>5} {'y':>5}"
    print(header)
    print("-" * len(header))
    for a, b, q, d, x, y in rows:
        print(f"{a:5} {b:5} {str(q):>6} {d:5} {x:5} {y:5}")

# Example:
rows = []
d, x, y = extended_euclid_table(5, 12, rows)
print_table(rows)