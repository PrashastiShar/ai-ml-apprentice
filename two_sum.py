def twoSum(nums, target):
    """
    Solve the Two Sum problem using hash map approach
    """
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

# Test cases
def test_twoSum():
    """Test function to verify our solution works"""
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([1, 2, 3, 4], 7, [2, 3])
    ]
    
    print("🧪 Testing Two Sum Solution...")
    for i, (nums, target, expected) in enumerate(test_cases):
        result = twoSum(nums, target)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"Test {i+1}: {status}")
        print(f"   Input: nums={nums}, target={target}")
        print(f"   Expected: {expected}, Got: {result}")
        print()

if __name__ == "__main__":
    test_twoSum()