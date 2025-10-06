# Test and verify the harmonic codes solution
def test_small_cases():
    """Test with small values to verify the pattern"""
    
    def brute_force(n):
        """Brute force for small n to verify pattern"""
        count = 0
        # Check all 2^n subsets
        for mask in range(1 << n):
            subset_sum = 0
            for i in range(n):
                if mask & (1 << i):
                    subset_sum += (i + 1)  # numbers are 1-indexed
            if subset_sum % 3 == 0:
                count += 1
        return count
    
    def formula_approach(n):
        """Use mathematical formula"""
        MOD = 1000000007
        
        def power_mod(base, exp, mod):
            result = 1
            base = base % mod
            while exp > 0:
                if exp % 2 == 1:
                    result = (result * base) % mod
                exp = exp >> 1
                base = (base * base) % mod
            return result
        
        # Corrected formula based on generating functions:
        # The number of subsets with sum ≡ 0 (mod 3) is:
        # (2^n + 2*cos(2πn/3)) / 3
        # 
        # For integer arithmetic:
        # If n ≡ 0 (mod 3): result = (2^n + 2) / 3
        # If n ≡ 1 (mod 3): result = (2^n - 1) / 3
        # If n ≡ 2 (mod 3): result = (2^n - 1) / 3
        
        power_2_n = power_mod(2, n, 3 * MOD)
        remainder = n % 3
        
        if remainder == 0:
            numerator = (power_2_n + 2) % (3 * MOD)
        else:
            numerator = (power_2_n - 1) % (3 * MOD)
        
        result = numerator // 3
        return result % MOD
    
    print("Testing small cases:")
    for n in range(1, 11):
        brute = brute_force(n)
        formula = formula_approach(n)
        status = "✓" if brute == formula else "✗"
        print(f"n={n}: brute={brute}, formula={formula} {status}")
    
    # Test the given sample
    print(f"\nSample test n=10: formula={formula_approach(10)} (expected 344)")

test_small_cases()
