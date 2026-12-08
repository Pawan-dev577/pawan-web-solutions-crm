def is_valid_brackets(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in s:
        # Agar khulne wala bracket hai toh stack mein daalo
        if ch in "({[":
            stack.append(ch)
        # Agar band hone wala bracket hai toh top se match karo
        elif ch in ")}]":
            if not stack or stack.pop() != pairs[ch]:
                return False

    # Agar saare brackets band ho gaye toh stack khali hoga
    return len(stack) == 0


# Test Cases
print("Test 1 ('({[]})'):", is_valid_brackets("({[]})"))
print("Test 2 ('([)]'):", is_valid_brackets("([)]"))
print("Test 3 ('((('):", is_valid_brackets("((("))
print("Test 4 ('{[]}()[{}]'):", is_valid_brackets("{[]}()[{}]"))