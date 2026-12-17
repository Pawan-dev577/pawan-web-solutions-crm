class TrieNode:
    def __init__(self):
        self.children = {}         # अक्षर -> अगला TrieNode
        self.is_end_of_word = False  # क्या यहाँ कोई पूरा शब्द खत्म होता है?

class Trie:
    def __init__(self):
        self.root = TrieNode()

    # 1. शब्द को Trie में जोड़ना
    def insert(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end_of_word = True

    # 2. पूरा शब्द ढूँढना (Exact Match)
    def search(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return curr.is_end_of_word

    # 3. सिर्फ़ शुरुआत (Prefix) चेक करना (Autocomplete जैसा)
    def starts_with(self, prefix):
        curr = self.root
        for ch in prefix:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return True

# Test Cases
trie = Trie()
trie.insert("apple")
trie.insert("app")
trie.insert("pawan")

print("Search 'apple':   ", trie.search("apple"))      # Expected: True
print("Search 'app':     ", trie.search("app"))        # Expected: True
print("Search 'appl':    ", trie.search("appl"))       # Expected: False (सिर्फ़ prefix है)
print("Starts with 'ap': ", trie.starts_with("ap"))    # Expected: True
print("Starts with 'paw':", trie.starts_with("paw"))   # Expected: True
print("Starts with 'cat':", trie.starts_with("cat"))   # Expected: False