# Find the correct pattern by examining the sequence
def find_pattern():
    """Find the correct recurrence or pattern"""
    
    def count_subsets(n):
        """Brute force count for small n"""
        count = 0
        for mask in range(1 << n):
            total = sum((i + 1) for i in range(n) if mask & (1 << i))
            if total % 3 == 0:
                count += 1
        return count
    
    # Compute first several values
    values = []
    for n in range(1, 16):
        val = count_subsets(n)
        values.append(val)
        print(f"f({n}) = {val}")
    
    print(f"\nFor n=10: f(10) = {values[9]} (expected 344)")
    
    # Look for recurrence relations
    print("\nChecking for recurrence relations:")
    for i in range(3, len(values)):
        # Check if f(n) = a*f(n-1) + b*f(n-2) + c*f(n-3)
        # For this type of problem, often f(n) = 2*f(n-1) + some correction
        print(f"f({i+1}) = {values[i]}, 2*f({i}) = {2*values[i-1]}, diff = {values[i] - 2*values[i-1]}")
    
    # Check another pattern: related to powers of 2
    print("\nRelation to powers of 2:")
    for i, val in enumerate(values[:10], 1):
        power_2 = 2 ** i
        ratio = val / power_2 if power_2 != 0 else 0
        print(f"f({i}) = {val}, 2^{i} = {power_2}, ratio = {ratio:.6f}")

find_pattern()
