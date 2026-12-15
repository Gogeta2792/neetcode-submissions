class TrieNode:

    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        root = self
        for c in word:
            if c not in root.children:
                root.children[c] = TrieNode()
            root = root.children[c]
        root.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        root = TrieNode()

        for word in words:
            root.addWord(word)

        res = set()
        visit = set()

        def backtrack(r, c, node, word):
            if not (0 <= r < ROWS) or not (0 <= c < COLS) or board[r][c] not in node.children or (r, c) in visit:
                return
            
            node = node.children[board[r][c]]
            word += board[r][c]

            if node.isWord:
                res.add(word)

            visit.add((r, c))
            backtrack(r + 1, c, node, word)
            backtrack(r - 1, c, node, word)
            backtrack(r, c + 1, node, word)
            backtrack(r, c - 1, node, word)
            visit.remove((r,c))

            return

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] in root.children:
                    backtrack(r, c, root, "")
        
        return list(res)