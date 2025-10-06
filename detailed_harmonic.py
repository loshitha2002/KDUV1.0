# More detailed mathematical analysis
def detailed_analysis():
    """More detailed analysis using generating functions"""
    
    def count_by_remainder(n):
        """Count numbers 1 to n by their remainder mod 3"""
        count_0 = n // 3  # multiples of 3
        count_1 = (n + 2) // 3  # numbers ≡ 1 (mod 3)
        count_2 = (n + 1) // 3  # numbers ≡ 2 (mod 3)
        return count_0, count_1, count_2
    
    def exact_formula(n):
        """Use the exact generating function approach"""
        # For subsets of {1,2,...,n}, we have:
        # count_0 numbers ≡ 0 (mod 3)  
        # count_1 numbers ≡ 1 (mod 3)
        # count_2 numbers ≡ 2 (mod 3)
        
        count_0, count_1, count_2 = count_by_remainder(n)
        
        # The generating function for subsets with sum ≡ 0 (mod 3) is:
        # (1+x^0)^count_0 * (1+x^1)^count_1 * (1+x^2)^count_2
        # We want coefficient of x^k where k ≡ 0 (mod 3)
        
        # Using roots of unity filter:
        # Answer = (2^count_0 * 2^count_1 * 2^count_2 + 
        #          2^count_0 * omega^count_1 * omega^(2*count_2) +
        #          2^count_0 * omega^(2*count_1) * omega^(4*count_2)) / 3
        # where omega = e^(2*pi*i/3)
        
        # Since omega^3 = 1, omega^4 = omega, etc.
        # omega^count_1 * omega^(2*count_2) = omega^(count_1 + 2*count_2)
        # omega^(2*count_1) * omega^(4*count_2) = omega^(2*count_1 + count_2) = omega^(2*(count_1 + count_2) - count_2)
        
        total_power = 2 ** n
        
        # For the omega terms:
        # omega^(count_1 + 2*count_2) and omega^(2*count_1 + count_2)
        # Note: count_1 + 2*count_2 + count_0 = some expression in terms of n
        
        exponent1 = (count_1 + 2 * count_2) % 3
        exponent2 = (2 * count_1 + count_2) % 3
        
        # omega^0 = 1, omega^1 = omega, omega^2 = omega^2
        # omega + omega^2 = -1 (since 1 + omega + omega^2 = 0)
        
        if exponent1 == 0 and exponent2 == 0:
            # Both omega terms are 1
            result = (total_power + 1 + 1) // 3
        elif exponent1 == exponent2:
            # Both omega terms are the same
            if exponent1 == 0:
                result = (total_power + 2) // 3
            else:
                result = (total_power - 1) // 3  # since omega + omega = 2*omega, but omega ≠ 1
        else:
            # omega terms cancel out (omega + omega^2 = -1)
            result = (total_power - 1) // 3
            
        return result, count_0, count_1, count_2
    
    def brute_force(n):
        count = 0
        for mask in range(1 << n):
            total = sum((i + 1) for i in range(n) if mask & (1 << i))
            if total % 3 == 0:
                count += 1
        return count
    
    print("n\tBrute\tExact\tc0\tc1\tc2\tExp1\tExp2")
    for n in range(1, 12):
        brute = brute_force(n)
        exact, c0, c1, c2 = exact_formula(n)
        exp1 = (c1 + 2 * c2) % 3
        exp2 = (2 * c1 + c2) % 3
        print(f"{n}\t{brute}\t{exact}\t{c0}\t{c1}\t{c2}\t{exp1}\t{exp2}")

detailed_analysis()
