class TrieNode:
    def __init__(self, char):
        self.char = char
        self.next = {}
        self.wordEnd = False

class PrefixTree:

    def __init__(self):
        self.first = TrieNode("")

    def insert(self, word: str) -> None:
        curr = self.first
        for char in word:
            if char not in curr.next:
                curr.next[char] = TrieNode(char)
            curr = curr.next[char]
        curr.wordEnd = True

    def search(self, word: str) -> bool:
        curr = self.first
        for char in word:
            if char not in curr.next:
                return False
            curr = curr.next[char]
        
        return curr.wordEnd

    def startsWith(self, prefix: str) -> bool:
        curr = self.first
        for char in prefix:
            if char not in curr.next:
                return False
            curr = curr.next[char]
        
        return True
        