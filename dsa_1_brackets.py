def is_valid_brackets(s: str) -> bool:
    stack = []
    # Closing bracket -> Opening bracket ki jodi (HashMap)
    pairs = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in pairs:
            # Agar stack khali hai ya top bracket match nahi karta
            top = stack.pop() if stack else "#"
            if pairs[char] != top:
                return False
        else:
            # Opening bracket ko stack mein dalo
            stack.append(char)

    # Agar saare brackets band ho gaye to stack khali hona chahiye
    return len(stack) == 0


# Interview Test Cases
test_cases = ["{[()]}", "([)]", "(((", "def add(a, b): return [a + b]"]

for code in test_cases:
    # Sirf brackets filter karke check karte hain
    only_brackets = "".join([c for c in code if c in "(){}[]"])
    print(f"Code: {code:30} -> Valid: {is_valid_brackets(only_brackets)}")