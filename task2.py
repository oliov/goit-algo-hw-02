from collections import deque
import re


def check_palindrome(input_string):
    regexp_pattern = r'[a-z0-9]'
    characters_list = re.findall(regexp_pattern, input_string.casefold())
    characters = deque(characters_list)
    while characters:
        right = characters.pop()
        if len(characters) == 0:
            break
        left = characters.popleft()
        if left != right:
            return False
    
    return True

test_0 = 'civil'
test_1 = 'test'
test_2 = 'civic'
test_3 = 'Never odd or even.'
test_4 = 'Now, sir, a war is won!'
test_5 = 'deed'
test_6 = 'd'
test_7 = 'The quick brown fox jumps over the lazy dog'
test_8 = ''
assert check_palindrome(test_0) == False
assert check_palindrome(test_1) == False
assert check_palindrome(test_2) == True
assert check_palindrome(test_3) == True
assert check_palindrome(test_4) == True
assert check_palindrome(test_5) == True
assert check_palindrome(test_6) == True
assert check_palindrome(test_7) == False
assert check_palindrome(test_8) == True
print('OK!')