# Test Banda's algorithm with the given example
def test_banda_algorithm():
    """Test the algorithm with the example from the image"""
    
    def simulate_banda_step_by_step(arrangement):
        """Simulate Banda's algorithm step by step"""
        print(f"Initial arrangement: {arrangement}")
        rotations = 0
        carriages = list(arrangement)
        
        for target_char in ['A', 'B', 'C', 'D']:
            print(f"\nLooking for carriage {target_char}")
            print(f"Current state: {''.join(carriages)}")
            
            if not carriages or target_char not in carriages:
                continue
                
            target_pos = carriages.index(target_char)
            print(f"{target_char} is at position {target_pos}")
            
            if target_pos == 0:
                print(f"{target_char} is already at front, removing it")
                carriages = carriages[1:]
                continue
            
            # Split and rotate
            left_part = carriages[:target_pos]
            right_part = carriages[target_pos:]
            
            print(f"Split: left={left_part}, right={right_part}")
            
            # Rotate: reverse the right part
            right_part.reverse()
            carriages = right_part + left_part
            rotations += 1
            
            print(f"After rotation {rotations}: {''.join(carriages)}")
            
            # Remove the target (now at front)
            carriages = carriages[1:]
            print(f"After removing {target_char}: {''.join(carriages)}")
        
        print(f"\nTotal rotations: {rotations}")
        return rotations
    
    # Test with the example: DACB
    print("Testing DACB (should require 5 rotations):")
    result = simulate_banda_step_by_step("DACB")
    
    print(f"\n" + "="*50)
    
    # Test with a few other arrangements to understand the pattern
    test_cases = ["ABCD", "DCBA", "BDAC", "CADB"]
    
    for case in test_cases:
        print(f"\nTesting {case}:")
        rotations = simulate_banda_step_by_step(case)

test_banda_algorithm()
