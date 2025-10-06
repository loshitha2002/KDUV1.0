def solve_harmonic_codes():
    """
    Count subsets of {1,2,...,N} with sum divisible by 3.
    
    Using DP approach with space optimization for large N.
    """
    
    N = int(input())
    MOD = 1000000007
    
    # dp[j] = number of subsets with sum ≡ j (mod 3)
    dp = [0, 0, 0]
    dp[0] = 1  # Empty subset has sum 0
    
    for i in range(1, N + 1):
        new_dp = [0, 0, 0]
        remainder = i % 3
        
        for j in range(3):
            # Don't include number i
            new_dp[j] = dp[j]
            
            # Include number i  
            prev_remainder = (j - remainder + 3) % 3
            new_dp[j] = (new_dp[j] + dp[prev_remainder]) % MOD
        
        dp = new_dp
    
    print(dp[0])

solve_harmonic_codes()
