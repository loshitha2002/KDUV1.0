# Debug version to test the logic more carefully
def debug_coconut_raffle():
    """
    Debug version with more detailed calculations
    """
    
    # Test with the sample input
    # 3 1
    # 2 0  (basket 1: 2 white, 0 black)
    # 1 1  (basket 2: 1 white, 1 black)
    # 0 2  (basket 3: 0 white, 2 black)
    # 1    (query for basket 1)
    
    baskets = [(2, 0), (1, 1), (0, 2)]
    N = 3
    K = 1  # 1-indexed
    
    print("Baskets:")
    for i, (W, B) in enumerate(baskets):
        prob_white = W / (W + B) if (W + B) > 0 else 0
        print(f"Basket {i+1}: {W} white, {B} black, P(White|Basket) = {prob_white:.6f}")
    
    # Method 1: Using law of total probability
    total_white_prob = 0.0
    for W, B in baskets:
        total_white_prob += W / (W + B)
    total_white_prob /= N
    
    print(f"\nMethod 1 - Total P(White) = {total_white_prob:.6f}")
    
    # For basket K (1-indexed)
    W_K, B_K = baskets[K-1]
    prob_white_given_K = W_K / (W_K + B_K)
    prob_basket_K = 1.0 / N
    
    result1 = (prob_white_given_K * prob_basket_K) / total_white_prob
    print(f"P(Basket {K} | White) = {result1:.6f}")
    
    # Method 2: Direct calculation
    # P(Basket K | White) = (W_K / total_white_coconuts)
    total_white_coconuts = sum(W for W, B in baskets)
    result2 = W_K / total_white_coconuts if total_white_coconuts > 0 else 0
    
    print(f"\nMethod 2 - Direct calculation:")
    print(f"Total white coconuts = {total_white_coconuts}")
    print(f"White in basket {K} = {W_K}")
    print(f"P(Basket {K} | White) = {result2:.6f}")
    
    print(f"\nExpected: 0.666667")
    
    # Let me think about this differently...
    # Actually, maybe the problem is asking for a different interpretation
    
    # Alternative interpretation: 
    # We pick a basket uniformly, then pick a coconut from that basket
    # Given that we got a white coconut, what's the probability it came from basket K?
    
    # This is equivalent to: out of all ways to get a white coconut,
    # what fraction come from basket K?
    
    # Total ways to get white = sum over all baskets of (probability of picking basket) * (white coconuts in basket)
    # Ways to get white from basket K = (1/N) * W_K
    # But this doesn't account for the total coconuts in each basket...
    
    print(f"\nMethod 3 - Weighted by basket size:")
    # Each basket is picked with probability 1/N
    # From basket i, probability of white is W_i/(W_i + B_i)
    # So probability of getting white from basket i is (1/N) * W_i/(W_i + B_i)
    
    prob_white_from_each = []
    for i, (W, B) in enumerate(baskets):
        prob = (1.0/N) * (W / (W + B)) if (W + B) > 0 else 0
        prob_white_from_each.append(prob)
        print(f"P(White from basket {i+1}) = {prob:.6f}")
    
    total_prob_white = sum(prob_white_from_each)
    result3 = prob_white_from_each[K-1] / total_prob_white if total_prob_white > 0 else 0
    
    print(f"Total P(White) = {total_prob_white:.6f}")
    print(f"P(Basket {K} | White) = {result3:.6f}")

debug_coconut_raffle()
