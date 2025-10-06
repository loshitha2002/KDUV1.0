# Test the coconut raffle solution
def test_sample():
    """Test with the given sample input"""
    
    # Sample: 3 baskets, 1 query
    # Basket 1: 2 white, 0 black
    # Basket 2: 1 white, 1 black  
    # Basket 3: 0 white, 2 black
    # Query: basket 1
    
    baskets = [(2, 0), (1, 1), (0, 2)]
    N = 3
    K = 1  # 1-indexed, so basket 0 in 0-indexed
    
    # Calculate P(White)
    total_white_prob = 0.0
    for W, B in baskets:
        total_white_prob += W / (W + B)
    total_white_prob /= N
    
    print(f"Basket probabilities of white:")
    for i, (W, B) in enumerate(baskets):
        prob = W / (W + B) if (W + B) > 0 else 0
        print(f"Basket {i+1}: {W}/{W+B} = {prob:.6f}")
    
    print(f"Total P(White) = {total_white_prob:.6f}")
    
    # For basket 1 (K=0 in 0-indexed)
    W_K, B_K = baskets[K-1]  # K is 1-indexed
    prob_white_given_K = W_K / (W_K + B_K)
    prob_basket_K = 1.0 / N
    
    result = (prob_white_given_K * prob_basket_K) / total_white_prob
    
    print(f"P(White | Basket {K}) = {prob_white_given_K:.6f}")
    print(f"P(Basket {K}) = {prob_basket_K:.6f}")
    print(f"P(Basket {K} | White) = {result:.6f}")
    print(f"Expected: 0.666667")
    
    # Manual calculation:
    # P(White | Basket 1) = 2/2 = 1.0
    # P(White | Basket 2) = 1/2 = 0.5  
    # P(White | Basket 3) = 0/2 = 0.0
    # P(White) = (1/3) * (1.0 + 0.5 + 0.0) = 1.5/3 = 0.5
    # P(Basket 1 | White) = (1.0 * 1/3) / 0.5 = (1/3) / 0.5 = 2/3 ≈ 0.666667 ✓

test_sample()
