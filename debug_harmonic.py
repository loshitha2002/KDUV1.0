# Debug the harmonic codes problem
def debug_harmonic():
    """Debug to find the correct formula"""
    
    def brute_force_count(n):
        """Count subsets with sum divisible by 3 using brute force"""
        count = 0
        for mask in range(1 << n):
            subset_sum = 0
            for i in range(n):
                if mask & (1 << i):
                    subset_sum += (i + 1)  # numbers are 1 to n
            if subset_sum % 3 == 0:
                count += 1
        return count
    
    # Test small cases to find the pattern
    print("n\tActual\t2^n\tMy Formula\tDifference")
    for n in range(1, 12):
        actual = brute_force_count(n)
        power_2_n = 2 ** n
        
        # My current formula
        if n % 3 == 0:
            my_formula = (power_2_n + 2) // 3
        else:
            my_formula = (power_2_n - 1) // 3
        
        diff = actual - my_formula
        print(f"{n}\t{actual}\t{power_2_n}\t{my_formula}\t\t{diff}")
    
    print(f"\nFor n=10: actual={brute_force_count(10)}, expected=344")
    
    # Let's analyze the pattern of differences
    print("\nAnalyzing the pattern...")
    
    # Try alternative formulas
    print("\nTesting alternative approaches:")
    for n in range(1, 12):
        actual = brute_force_count(n)
        power_2_n = 2 ** n
        
        # Alternative formula 1: Different handling based on n%3
        if n % 3 == 0:
            alt1 = (power_2_n + 2) // 3
        elif n % 3 == 1:
            alt1 = (power_2_n + 1) // 3  # Changed from -1 to +1
        else:  # n % 3 == 2
            alt1 = (power_2_n - 1) // 3
        
        # Alternative formula 2: Using omega roots of unity more carefully
        # The correct formula might involve (-1)^(n//3) terms
        
        print(f"n={n}: actual={actual}, alt1={alt1}, diff={actual-alt1}")

debug_harmonic()
