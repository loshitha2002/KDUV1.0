def solve_turntable():
    """
    Find the k-th lexicographic maximix arrangement for n carriages.
    """
    
    def count_rotations(arrangement):
        """Count rotations needed using Banda's algorithm"""
        rotations = 0
        carriages = list(arrangement)
        
        # Process each target letter in alphabetical order
        for target_ord in range(ord('A'), ord('A') + len(arrangement)):
            target = chr(target_ord)
            
            if not carriages or target not in carriages:
                continue
            
            # Find target position
            target_pos = carriages.index(target)
            
            # If target is already at front, just remove it
            if target_pos == 0:
                carriages = carriages[1:]
                continue
            
            # Split into engine part and turntable part
            engine_part = carriages[:target_pos]
            turntable_part = carriages[target_pos:]
            
            # Turntable rotates 180 degrees (reverses)
            turntable_part.reverse()
            
            # Rejoin: turntable part comes first, then engine part
            carriages = turntable_part + engine_part
            rotations += 1
            
            # Remove the target (now at front)
            carriages = carriages[1:]
        
        return rotations
    
    # Read input
    n, k = map(int, input().split())
    
    # Generate all permutations and find maximix arrangements
    from itertools import permutations
    
    letters = [chr(ord('A') + i) for i in range(n)]
    all_arrangements = [''.join(p) for p in permutations(letters)]
    
    # Find maximum rotations
    max_rotations = 0
    for arrangement in all_arrangements:
        rotations = count_rotations(arrangement)
        max_rotations = max(max_rotations, rotations)
    
    # Collect all maximix arrangements
    maximix = []
    for arrangement in all_arrangements:
        if count_rotations(arrangement) == max_rotations:
            maximix.append(arrangement)
    
    # Sort lexicographically
    maximix.sort()
    
    # Return k-th arrangement (1-indexed)
    print(maximix[k-1])

solve_turntable()

solve_turntable()
