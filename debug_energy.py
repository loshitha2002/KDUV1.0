# Let me re-analyze the game more carefully
def detailed_analysis():
    """
    Re-analyze the energy shards game with careful dynamic programming
    """
    
    # Let's compute winning/losing positions for larger range
    max_n = 50
    
    # winning[i] = True if current player can force a win from position i
    # winning[i] = False if current player will lose with optimal play
    winning = [False] * (max_n + 1)
    
    # Base case: position 0 means no shards left
    # But we need to think about this differently...
    
    # Actually, let's think about this step by step:
    # Position n means there are n shards left, and it's current player's turn
    
    # If n = 1: current player MUST take 1, opponent faces 0 (game over), current player loses
    # If n = 2: current player MUST take 1 or 2, opponent faces 1 or 0, current player loses  
    # If n = 3: current player MUST take 1, 2, or 3, opponent faces 2, 1, or 0, current player loses
    
    # Wait, I think I misunderstood. Let me re-read the problem...
    # "The guardian who absorbs the last energy shard is cursed and loses"
    
    # So if it's your turn and there are 1, 2, or 3 shards, you MUST take some,
    # and if you take the last one, you lose.
    
    winning[0] = False  # This shouldn't happen in game flow
    winning[1] = False  # Must take 1, you lose
    winning[2] = False  # Must take 1 or 2, if you take 2 you lose, if you take 1 opponent gets 1 and loses... wait
    
    # Let me think again:
    # n=1: You must take 1 (the last), you lose → False
    # n=2: You can take 1 (leaving 1 for opponent, opponent loses) → True
    # n=3: You can take 1 (leaving 2), or 2 (leaving 1), or 3 (you lose)
    #      If you take 1 → opponent faces 2 → opponent can win → you lose
    #      If you take 2 → opponent faces 1 → opponent loses → you win
    #      So you should take 2 → True
    # n=4: You can take 1 (leaving 3), 2 (leaving 2), or 3 (leaving 1)
    #      leaving 3 → opponent can win → bad for you
    #      leaving 2 → opponent can win → bad for you  
    #      leaving 1 → opponent loses → good for you
    #      So you should take 3 → True
    
    for i in range(1, max_n + 1):
        winning[i] = False
        
        # Try taking 1, 2, or 3 shards
        for take in [1, 2, 3]:
            if take <= i:
                remaining = i - take
                
                if remaining == 0:
                    # You took the last shard, you lose
                    continue
                else:
                    # Opponent faces 'remaining' shards
                    # If opponent is in losing position, you win
                    if not winning[remaining]:
                        winning[i] = True
                        break
    
    print("Corrected analysis:")
    for i in range(1, min(25, max_n + 1)):
        winner = "First" if winning[i] else "Second"
        print(f"n={i:2d}: {winner:6s} guardian wins")
    
    # Check what pattern emerges
    print("\nLooking for pattern:")
    for i in range(1, min(25, max_n + 1)):
        mod4 = i % 4
        winner = "First" if winning[i] else "Second"
        print(f"n={i:2d} (mod 4 = {mod4}): {winner}")

detailed_analysis()
