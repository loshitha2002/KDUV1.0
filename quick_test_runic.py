# Quick test for PROGRAMMING
from collections import Counter

def quick_test():
    s = "PROGRAMMING"
    char_count = Counter(s)
    chars = sorted(char_count.keys())
    n = len(s)
    memo = {}
    
    def backtrack(position, last_char_idx, counts_tuple):
        if position == n:
            return 1
        
        state = (position, last_char_idx, counts_tuple)
        if state in memo:
            return memo[state]
        
        total = 0
        counts_list = list(counts_tuple)
        
        for i, char in enumerate(chars):
            if counts_list[i] > 0 and i != last_char_idx:
                counts_list[i] -= 1
                new_counts = tuple(counts_list)
                total += backtrack(position + 1, i, new_counts)
                counts_list[i] += 1
        
        memo[state] = total
        return total
    
    initial_counts = tuple(char_count[char] for char in chars)
    result = backtrack(0, -1, initial_counts)
    
    print(f"PROGRAMMING: {result}")
    print(f"Expected: 2772000")
    print(f"Correct: {result == 2772000}")

quick_test()
