def is_palindrome(word: str) -> bool:
    left = 0
    right = len(word) - 1

    while left < right:

        if word[left] != word[right]:
            return False

        left += 1
        right -= 1

    return True


# Test Cases
print("naman ->", is_palindrome("naman"))
print("madam ->", is_palindrome("madam"))
print("pawan ->", is_palindrome("pawan"))
print("level ->", is_palindrome("level"))
print("hello ->", is_palindrome("hello"))