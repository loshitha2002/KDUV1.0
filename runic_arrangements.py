def solve_runic_arrangements():
    """
    Count arrangements of a word where no two identical letters are adjacent.
    
    Approach:
    1. Count frequency of each character
    2. Use backtracking with memoization to generate valid arrangements
    3. Optimize using state compression for memoization
    """
    
    s = input().strip()
    
    # Count frequency of each character
    from collections import Counter
    char_count = Counter(s)
    
    # Convert to sorted list for consistent state representation
    chars = sorted(char_count.keys())
    char_to_idx = {char: i for i, char in enumerate(chars)}
    n = len(s)
    
    # Memoization cache
    memo = {}
    
    def backtrack(position, last_char_idx, counts_tuple):
        """
        Backtrack to count valid arrangements with memoization
        
        position: current position in the arrangement
        last_char_idx: index of character placed at position-1 (-1 if position=0)
        counts_tuple: tuple of remaining counts for each character (for hashing)
        """
        
        if position == n:
            return 1  # Found a complete valid arrangement
        
        # Check memo
        state = (position, last_char_idx, counts_tuple)
        if state in memo:
            return memo[state]
        
        total = 0
        counts_list = list(counts_tuple)
        
        # Try placing each available character at current position
        for i, char in enumerate(chars):
            if counts_list[i] > 0 and i != last_char_idx:
                # Place this character
                counts_list[i] -= 1
                new_counts = tuple(counts_list)
                
                # Recurse to next position
                total += backtrack(position + 1, i, new_counts)
                
                # Backtrack
                counts_list[i] += 1
        
        memo[state] = total
        return total
    
    # Convert initial counts to tuple for hashing
    initial_counts = tuple(char_count[char] for char in chars)
    
    # Start backtracking from position 0
    result = backtrack(0, -1, initial_counts)
    print(result)

solve_runic_arrangements()
