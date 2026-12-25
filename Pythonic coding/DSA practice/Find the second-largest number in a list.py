
def second_largest(nums):
    max_number=float('-inf')
    second_largest=float('-inf')
    for num in nums:
        if num>max_number:
            second_largest=max_number
            max_number=num
        elif num>second_largest and num<max_number:
            second_largest=num
    if second_largest==float('-inf'):
        second_largest=None
    return second_largest



# Test Cases
test_cases = [
    ([10, 20, 30, 40, 50], 40),
    ([5, 5, 4, 3, 2], 4),
    ([-10, -20, -5, -30], -10),
    ([100], None),
    ([7, 7, 7, 7], None)
]


# Test Runner
for i, (input_value, expected) in enumerate(test_cases, 1):
    result = second_largest(input_value)

    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
