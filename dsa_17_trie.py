class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class ClientAutocompleteTrie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.is_end = True

    def starts_with(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True

    def search_exact(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end


# Interview Test Case: Autocomplete Search Engine
trie = ClientAutocompleteTrie()
for name in ["pawan", "pawan_web", "payal", "rohan"]:
    trie.insert(name)

print("Prefix 'paw' exists?  :", trie.starts_with("paw"))
print("Exact 'pawan' exists? :", trie.search_exact("pawan"))
print("Exact 'pawa' exists?  :", trie.search_exact("pawa"))
print("Prefix 'xyz' exists?  :", trie.starts_with("xyz"))