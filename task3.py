from queue import LifoQueue # Found on https://docs.python.org/3/library/queue.html


def check_brackets(input_string):
    stack = LifoQueue()
    brackets = {'(': ')', '[': ']', '{': '}'}
    for char in input_string:
        if char in brackets:
            stack.put(char)
        if char in brackets.values():
            if char == brackets[stack.get()]:
                continue
            else:
                return False

    if stack.empty():
        return True
    else: 
        return False


test_1 = '( ){[ 1 ]( 1 + 3 )( ){ }}' #: Симетрично
test_2 = '( 23 ( 2 - 3);'#: Несиметрично
test_3 = '( 11 }'#: Несиметрично

assert check_brackets(test_1) == True
assert check_brackets(test_2) == False
assert check_brackets(test_3) == False

print('OK!')