class TrieNode:

    def __init__(self):
        self.children = {}
        self.isWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.isWord = True

    def search(self, word: str) -> bool:
        def dfs(i, node):
            if i == len(word):
                return node.isWord

            c = word[i]

            if c == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            
            else:
                if c not in node.children:
                    return False
                node = node.children[c]

                return dfs(i + 1, node)
        
        return dfs(0, self.root)