def longest_valid_parentheses(s):
    stack = [-1]  # Initialize stack with -1
    max_length = 0

    for i, char in enumerate(s):
        if char == '(':
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)
            else:
                max_length = max(max_length, i - stack[-1])

    return max_length

# Example usage:
print(longest_valid_parentheses("((()"))    # Output: 2
print(longest_valid_parentheses(")()())"))  # Output: 4
print(longest_valid_parentheses("())()"))   # Output: 2