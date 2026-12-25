
def remove_duplicates(s):
    new_string=''
    freq_counter={}
    for ch in s:
        freq_counter[ch]=freq_counter.get(ch,0)+1
        if freq_counter[ch]==1:
            new_string=new_string+ch
    return new_string



# Test Cases
test_cases = [
    ("programming", "progamin"),
    ("hello", "helo"),
    ("aaaaa", "a"),
    ("abcde", "abcde"),
    ("Hello World", "Helo Wrd")
]


# Test Runner
for i, (input_value, expected) in enumerate(test_cases, 1):
    result = remove_duplicates(input_value)

    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
