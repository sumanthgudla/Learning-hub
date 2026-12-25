
def first_non_repeating(s):
    frequency_counter={}
    for ch in s:
        frequency_counter[ch]=frequency_counter.get(ch,0)+1
    for ch in s:
        if frequency_counter[ch]==1:
            return ch
    return None


# Test Cases
test_cases = [
    ("swiss", "w"),
    ("aabbc", "c"),
    ("aabbcc", None),
    ("programming", "p"),
    ("success", "u")
]


# Test Runner
for i, (input_value, expected) in enumerate(test_cases, 1):
    result = first_non_repeating(input_value)

    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
