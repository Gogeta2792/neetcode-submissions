class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = defaultdict(int)

        for index, letter in enumerate(s):
            lastIdx[letter] = index

        res = []
        size, pos = 0, 0

        for index, letter in enumerate(s):
            size += 1
            pos = max(pos, lastIdx[letter])
            if index == pos:
                res.append(size)
                size = 0
        
        return res
            