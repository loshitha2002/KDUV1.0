# Let me verify the mathematical approach more carefully
def verify_math():
    """Verify the mathematical formula with small test cases"""
    
    def count_subsets_brute(n):
        """Count subsets with sum divisible by 3 using brute force"""
        count = 0
        for mask in range(1 << n):
            total = 0
            for i in range(n):
                if mask & (1 << i):
                    total += (i + 1)
            if total % 3 == 0:
                count += 1
        return count
    
    # Test small values and find the correct pattern
    print("n\tBrute\t2^n\tPattern")
    for n in range(1, 13):
        brute = count_subsets_brute(n)
        power_2 = 2 ** n
        
        # Try different formulas
        if n % 3 == 0:
            formula1 = (power_2 + 2) // 3
        else:
            formula1 = (power_2 - 1) // 3
            
        # Alternative formula based on generating functions
        remainder = n % 3
        if remainder == 0:
            formula2 = (power_2 + 2) // 3
        elif remainder == 1:
            formula2 = (power_2 - 1) // 3
        else:  # remainder == 2
            formula2 = (power_2 - 1) // 3
        
        print(f"{n}\t{brute}\t{power_2}\t{formula1} {'✓' if brute == formula1 else '✗'}")
        
    print(f"\nFor n=10: brute force gives {count_subsets_brute(10)}")

verify_math()
