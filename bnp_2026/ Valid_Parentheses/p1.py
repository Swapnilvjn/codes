s = "([)]"

def check_parentheses(s):
    no_of_chars = len(s)

    stack = []
    if no_of_chars % 2 != 0:
        stack = []
    
    brackets = {'(' : ')', '{' : '}', '[' : ']'}
    for char in s:
        if char in brackets:
            stack.append({'char': char, 'close_bracket': brackets[char]})
        else:
            last_bracket = stack.pop()
            if last_bracket['close_bracket'] != char:
                stack.append(last_bracket)

    return len(stack) == 0

check = check_parentheses(s)
print(check)