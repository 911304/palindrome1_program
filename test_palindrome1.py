from palindrome import check_palindrome

def test_palindrome_case1():
    expected_output = True
    assert check_palindrome("madam") == expected_output

def test_palindrome_case2():
    expected_output = False
    assert check_palindrome("hello") == expected_output

def test_palindrome_case3():
    expected_output = True
    assert check_palindrome("nurses run") == expected_output
    