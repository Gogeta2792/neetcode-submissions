class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = defaultdict(int)

        for i, c in enumerate(s):
            lastIdx[c] = i
        
        res = []
        size, pos = 0, 0

        for i, c in enumerate(s):
            size += 1
            pos = max(pos, lastIdx[c])
            if i == pos:
                res.append(size)
                size = 0
        
        return res
