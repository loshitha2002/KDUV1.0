# Debug the turntable algorithm
def debug_turntable():
    """Debug the algorithm to understand the issue"""
    
    def simulate_banda_simple(arrangement):
        """Simple simulation of Banda's algorithm"""
        print(f"\nTesting arrangement: {arrangement}")
        rotations = 0
        carriages = list(arrangement)
        
        for target in 'ABCD':
            print(f"\nLooking for {target}")
            print(f"Current: {''.join(carriages)}")
            
            if not carriages:
                break
                
            # Find target position
            if target not in carriages:
                continue
                
            target_pos = carriages.index(target)
            print(f"{target} is at position {target_pos}")
            
            # If already at front, just remove it
            if target_pos == 0:
                print(f"{target} already at front, removing")
                carriages = carriages[1:]
                continue
            
            # Split: engine part (0 to target_pos-1), turntable part (target_pos onwards)
            engine_part = carriages[:target_pos]
            turntable_part = carriages[target_pos:]
            
            print(f"Engine part: {engine_part}")
            print(f"Turntable part: {turntable_part}")
            
            # Turntable rotates 180 degrees (reverses)
            turntable_part.reverse()
            print(f"After rotation: {turntable_part}")
            
            # Rejoin: turntable + engine
            carriages = turntable_part + engine_part
            rotations += 1
            
            print(f"After rejoining: {''.join(carriages)} (rotation #{rotations})")
            
            # Remove target (now at front)
            carriages = carriages[1:]
            print(f"After removing {target}: {''.join(carriages)}")
        
        print(f"Total rotations: {rotations}")
        return rotations
    
    # Test the given examples
    test_cases = ["DACB", "BACD", "ABCD", "DCBA"]
    
    results = {}
    for case in test_cases:
        rotations = simulate_banda_simple(case)
        results[case] = rotations
    
    print(f"\nResults:")
    for case, rotations in sorted(results.items(), key=lambda x: x[1], reverse=True):
        print(f"{case}: {rotations} rotations")
    
    # Find which has maximum rotations
    max_rotations = max(results.values())
    maximix = [case for case, rot in results.items() if rot == max_rotations]
    print(f"\nMaximix arrangements: {sorted(maximix)}")

debug_turntable()
