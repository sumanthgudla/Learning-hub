
def is_palindrome(s):
    low=0
    high=len(s)-1
    while low<high:
        if(s[low]!=s[high]):
            return False
        low+=1
        high-=1
    return True


# Test Cases
test_cases = [
    ("madam", True),
    ("racecar", True),
    ("hello", False),
    ("a", True),
    ("Sumanth", False)
]


# Test Runner
for i, (input_value, expected) in enumerate(test_cases, 1):
    result = is_palindrome(input_value)

    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
