# Coconut Raffle Solution
# Using Bayes' theorem to find P(Basket K | White Coconut)

N, Q = map(int, input().split())

# Read basket contents
baskets = []
for _ in range(N):
    W, B = map(int, input().split())
    baskets.append((W, B))

# Calculate probabilities for each basket
white_probs = []
for W, B in baskets:
    total = W + B
    if total > 0:  # Constraint ensures this is always true
        white_probs.append(W / total)
    else:
        white_probs.append(0)

# Sum of white coconut probabilities across all baskets
sum_probs = sum(white_probs)

# Process each query
for _ in range(Q):
    K = int(input())
    basket_index = K - 1  # Convert to 0-indexed
    
    # Calculate conditional probability using Bayes' theorem
    # P(Basket K | White) = P(White | Basket K) / Sum[P(White | Basket i)]
    if sum_probs > 0:
        result = white_probs[basket_index] / sum_probs
        print("{:.6f}".format(result))
    else:
        # This should not happen given the constraints
        print("0.000000")
