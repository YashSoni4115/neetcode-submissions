class TrieNode():
    def __init__(self, char):
        self.char = char
        self.next = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.start = TrieNode("")

    def addWord(self, word: str) -> None:
        curr = self.start
        for char in word:
            if char not in curr.next:
                curr.next[char] = TrieNode(char)
            curr = curr.next[char]
        
        curr.end = True

    def search(self, word: str, start = None) -> bool:
        if not start:
            start = self.start
        
        if word == '' and start.end:
            return True
        
        curr = start

        res = False

        for i, char in enumerate(word):
            if char == '.':
                for k, v in curr.next.items():
                    res = res or self.search(word[i+1:], v)
                
                return res
            
            else:
                if char not in curr.next:
                    return False
                else:
                    curr = curr.next[char]
                    if i == len(word) - 1 and curr.end:
                        return True
        
        return res 
    
