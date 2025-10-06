import sys

def extended_gcd(a, b):
    """
    Extended Euclidean Algorithm to find g, x, y such that ax + by = g, where g = gcd(a, b).
    Returns a tuple (g, x, y).
    """
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = extended_gcd(b % a, a)
        return (g, x - (b // a) * y, y)

def solve_diophantine():
    """
    Solves the linear Diophantine equation ax + by = c for integers x and y.
    Finds the solution that minimizes |x|, then y.
    """
    try:
        t_str = sys.stdin.readline()
        if not t_str: return
        t = int(t_str)
        for _ in range(t):
            line = sys.stdin.readline()
            if not line: continue
            a, b, c = map(int, line.strip().split())

            if a == 0 and b == 0:
                if c == 0:
                    print("x = 0, y = 0")
                else:
                    print("No solution")
                continue

            g, x_prime, y_prime = extended_gcd(abs(a), abs(b))

            if c % g != 0:
                print("No solution")
                continue
            
            # Adjust x_prime and y_prime for the signs of a and b
            if a < 0:
                x_prime = -x_prime
            if b < 0:
                y_prime = -y_prime

            # A particular solution
            x0 = x_prime * (c // g)
            y0 = y_prime * (c // g)

            # General solution is:
            # x = x0 + k * (b / g)
            # y = y0 - k * (a / g)
            
            # We want to find k that minimizes |x0 + k * (b/g)|
            # This k is close to -x0 / (b/g)
            b_g = b // g
            a_g = a // g

            if b_g == 0: # This happens if b is 0
                # Equation is ax = c. x = c/a. y can be anything.
                # We need smallest y, so we choose y=0.
                if c % a == 0:
                    print(f"x = {c // a}, y = 0")
                else:
                    print("No solution") # Should be caught by c % g check
                continue
            
            # Find the k that brings x closest to 0.
            # k should be approximately -x0 / b_g
            k = -x0 // b_g
            
            # Check k and k+1 to find the one that gives smaller |x|
            x1 = x0 + k * b_g
            y1 = y0 - k * a_g
            
            k_alt = k + 1
            x2 = x0 + k_alt * b_g
            y2 = y0 - k_alt * a_g

            # Choose the solution with the smallest |x|, then smallest y
            if abs(x1) < abs(x2):
                print(f"x = {x1}, y = {y1}")
            elif abs(x2) < abs(x1):
                print(f"x = {x2}, y = {y2}")
            else: # abs(x1) == abs(x2)
                if y1 <= y2:
                    print(f"x = {x1}, y = {y1}")
                else:
                    print(f"x = {x2}, y = {y2}")

    except (IOError, ValueError):
        pass

solve_diophantine()
