def solve_energy_shards():
    """
    Solve the energy shards game using dynamic programming.
    
    Rules:
    - Players alternate turns  
    - On each turn, take 1, 2, or 3 shards
    - Player who takes the LAST shard LOSES (misère game)
    - Both play optimally
    """
    
    n = int(input())
    
    # For small values, compute directly using DP
    if n <= 1000:  # Given constraint
        # winning[i] = True if current player can win from position i
        winning = [False] * (n + 1)
        
        # Base cases
        if n >= 1:
            winning[1] = False  # Must take last shard, lose
        
        # Fill DP table
        for i in range(2, n + 1):
            winning[i] = False
            
            # Try taking 1, 2, or 3 shards
            for take in [1, 2, 3]:
                if take <= i:
                    remaining = i - take
                    
                    if remaining == 0:
                        # Taking last shard means you lose
                        continue
                    else:
                        # If opponent is in losing position, you can win
                        if not winning[remaining]:
                            winning[i] = True
                            break
        
        if winning[n]:
            print("First guardian wins")
        else:
            print("Second guardian wins")
    else:
        # For larger n, we would need to find the pattern
        # But given constraint is n <= 1000, DP is sufficient
        print("Second guardian wins")  # Fallback

solve_energy_shards()
