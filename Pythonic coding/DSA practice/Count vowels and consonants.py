
def count_vowels_consonants(s):
    ovwels_count=0
    cons_count=0
    ovwels=('a','e','i','o','u')
    for ch in s:
        if ch.lower() in ovwels:
            ovwels_count+=1
        elif ch.isalpha():
            cons_count+=1
    return (ovwels_count,cons_count)

    # Write your logic here
    pass


# Test Cases
test_cases = [
    ("hello", (2, 3)),
    ("Python", (1, 5)),
    ("AEIOU", (5, 0)),
    ("Hello World", (3, 7)),
    ("Python123! @AI", (4, 5))
]


# Test Runner
for i, (input_value, expected) in enumerate(test_cases, 1):
    result = count_vowels_consonants(input_value)

    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
