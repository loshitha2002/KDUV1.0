# Detailed game theory analysis for energy shards
def analyze_game():
    """
    Analyze the game using dynamic programming to verify the pattern
    """
    
    # For small n, compute winning/losing positions directly
    max_n = 20
    
    # dp[i] = True if position i is winning for current player
    # dp[i] = False if position i is losing for current player
    dp = [False] * (max_n + 1)
    
    # Base cases: if n <= 3, current player must take all and loses
    dp[1] = False  # Must take 1, lose
    dp[2] = False  # Must take all, lose  
    dp[3] = False  # Must take all, lose
    
    # For each position, check if there's a winning move
    for i in range(4, max_n + 1):
        # Try taking 1, 2, or 3 shards
        # If any move leads to a losing position for opponent, this is winning
        can_win = False
        for take in [1, 2, 3]:
            if i - take >= 0 and not dp[i - take]:
                can_win = True
                break
        dp[i] = can_win
    
    print("Position analysis (True = First player wins, False = Second player wins):")
    for i in range(1, max_n + 1):
        winner = "First" if dp[i] else "Second"
        mod4 = i % 4
        print(f"n={i:2d}: {winner:6s} wins (n%4={mod4}) - {'✓' if (dp[i] and mod4==0) or (not dp[i] and mod4!=0) else '✗'}")
    
    # Verify the pattern holds
    pattern_correct = True
    for i in range(1, max_n + 1):
        expected_first_wins = (i % 4 == 0)
        actual_first_wins = dp[i]
        if expected_first_wins != actual_first_wins:
            pattern_correct = False
            print(f"Pattern breaks at n={i}")
    
    if pattern_correct:
        print(f"\n✓ Pattern confirmed: n % 4 == 0 → First wins, else Second wins")
    else:
        print(f"\n✗ Pattern is incorrect!")

analyze_game()
