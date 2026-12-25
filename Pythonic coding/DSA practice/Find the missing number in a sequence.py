
def find_missing_number(nums, n):
    print(n)
    sum_nums=(n*n+1)//2
    print(sum_nums)
    return sum_nums-sum(nums)


# Test Cases
test_cases = [
    ([1, 2, 4, 5], 5, 3),
    ([2, 3, 4, 5], 5, 1),
    ([1, 2, 3, 4], 5, 5),
    ([1, 3, 4, 5, 6], 6, 2),
    ([2], 2, 1)
]


# Test Runner
for i, (input_value, n, expected) in enumerate(test_cases, 1):
    result = find_missing_number(input_value, n)

    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"n:        {n}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
