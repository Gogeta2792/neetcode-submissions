class TrieNode:

    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        curr = self
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        
        root = TrieNode()
        for word in words:
            root.addWord(word)

        res, visited = set(), set()

        def backtrack(r, c, node, word):
            if not (0 <= r < ROWS) or not (0 <= c < COLS) or (r, c) in visited or board[r][c] not in node.children:
                return

            visited.add((r, c))

            word += board[r][c]
            node = node.children[board[r][c]]

            if node.isWord:
                res.add(word)

            backtrack(r + 1, c, node, word)
            backtrack(r - 1, c, node, word)
            backtrack(r, c + 1, node, word)
            backtrack(r, c - 1, node, word)

            visited.remove((r, c))
            

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] in root.children:
                    backtrack(r, c, root, "")
        
        return list(res)