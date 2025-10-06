# Test the runic arrangements solution
def test_solution():
    """Test with the given examples"""
    
    from collections import Counter
    
    def count_arrangements(s):
        char_count = Counter(s)
        n = len(s)
        
        def backtrack(position, last_char, remaining_counts):
            if position == n:
                return 1
            
            total = 0
            for char in remaining_counts:
                if remaining_counts[char] > 0 and char != last_char:
                    remaining_counts[char] -= 1
                    total += backtrack(position + 1, char, remaining_counts)
                    remaining_counts[char] += 1
            
            return total
        
        return backtrack(0, None, dict(char_count))
    
    # Test cases
    test_cases = [
        ("PROGRAMMING", 2772000),
        ("LEVEL", 12),
        ("AAB", 2),  # Additional test: ABA, BAB
        ("ABC", 6),  # All permutations valid
        ("AA", 0),   # No valid arrangements
    ]
    
    for word, expected in test_cases:
        result = count_arrangements(word)
        status = "✓" if result == expected else "✗"
        print(f"{word}: {result} (expected {expected}) {status}")

test_solution()
