
def reverse_string(s):
    list_s=list(s)
    low=0
    high=len(list_s)-1
    while low<high:
        temp=list_s[low]
        list_s[low]=list_s[high]
        list_s[high]=temp
        low+=1
        high-=1
    s=''.join(list_s)
    return s



# Test Case 1
s = "hello"
expected = "olleh"

# Test Case 2
s = "Python"
expected = "nohtyP"

# Test Case 3
s = "a"
expected = "a"

# Test Case 4
s = "12345"
expected = "54321"

# Test Case 5
s = "Hello World"
expected = "dlroW olleH"


# Run all test cases
test_cases = [
    ("hello", "olleh"),
    ("Python", "nohtyP"),
    ("a", "a"),
    ("12345", "54321"),
    ("Hello World", "dlroW olleH")
]

for i, (input_value, expected) in enumerate(test_cases, 1):
    result = reverse_string(input_value)
    print(f"Test Case {i}:")
    print(f"Input:    {input_value}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {'PASS' if result == expected else 'FAIL'}")
    print("-" * 30)
