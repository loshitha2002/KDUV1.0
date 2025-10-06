# Test the corrected solution
def test_corrected_solution():
    """Test the DP solution and find the pattern"""
    
    def solve_dp(n):
        if n == 0:
            return True  # No shards left, previous player won
        if n == 1:
            return False  # Must take last shard, lose
        
        winning = [False] * (n + 1)
        winning[1] = False
        
        for i in range(2, n + 1):
            winning[i] = False
            for take in [1, 2, 3]:
                if take <= i:
                    remaining = i - take
                    if remaining == 0:
                        continue  # Taking last shard = lose
                    else:
                        if not winning[remaining]:
                            winning[i] = True
                            break
        
        return winning[n]
    
    # Test for first 20 values
    print("DP Results:")
    results = []
    for i in range(1, 21):
        can_win = solve_dp(i)
        winner = "First" if can_win else "Second"
        results.append(can_win)
        print(f"n={i:2d}: {winner:6s} guardian wins")
    
    # Check for patterns
    print(f"\nSample test case n=17: {'First' if solve_dp(17) else 'Second'} guardian wins")
    
    # Look for modular patterns
    print("\nChecking patterns:")
    for mod in [2, 3, 4, 5]:
        pattern_holds = True
        pattern_desc = []
        for i in range(1, 21):
            remainder = i % mod
            if len(pattern_desc) <= remainder:
                pattern_desc.extend([None] * (remainder + 1 - len(pattern_desc)))
            
            if pattern_desc[remainder] is None:
                pattern_desc[remainder] = results[i-1]
            elif pattern_desc[remainder] != results[i-1]:
                pattern_holds = False
                break
        
        if pattern_holds:
            print(f"Pattern mod {mod}: {pattern_desc}")

test_corrected_solution()
