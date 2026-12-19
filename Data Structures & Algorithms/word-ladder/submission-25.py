class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        
        wordList.append(beginWord)
        patternMap = defaultdict(list)

        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:]
                patternMap[pattern].append(word)
        
        q = deque([beginWord])
        visit = set([beginWord])

        res = 1

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1:]
                    for nei in patternMap[pattern]:
                        if nei in visit:
                            continue
                        else:
                            q.append(nei)
                            visit.add(nei)
            res += 1
        
        return 0