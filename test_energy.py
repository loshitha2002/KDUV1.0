# Test the energy shards solution
def test_solution():
    """Test with sample and additional cases"""
    
    def check_winner(n):
        if n % 4 == 0:
            return "First guardian wins"
        else:
            return "Second guardian wins"
    
    # Sample test case
    print(f"n=17: {check_winner(17)}")  # Should be "Second guardian wins"
    
    # Additional test cases to verify pattern
    test_cases = [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 17, 20]
    
    print("\nAll test cases:")
    for n in test_cases:
        result = check_winner(n)
        remainder = n % 4
        print(f"n={n:2d}, n%4={remainder}, winner: {result}")
    
    print("\nVerifying the pattern:")
    print("n % 4 == 0 → First guardian wins")
    print("n % 4 != 0 → Second guardian wins")

test_solution()
