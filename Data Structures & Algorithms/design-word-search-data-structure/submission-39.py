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
            for idx in range(i, len(word)):
                c = word[idx]

                if c == ".":
                    for child in node.children.values():
                        if dfs(idx + 1, child):
                            return True
                    return False
                
                else:
                    if c not in node.children:
                        return False
                    node = node.children[c]

            return node.isWord
        
        return dfs(0, self.root)