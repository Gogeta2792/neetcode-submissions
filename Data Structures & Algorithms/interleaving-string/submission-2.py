class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        cnt_s1_s2 = [0] * 26
        cnt_s3 = [0] * 26

        for c in s1:
            cnt_s1_s2[ord(c) - ord('a')] += 1
        for c in s2:
            cnt_s1_s2[ord(c) - ord('a')] += 1
        for c in s3:
            cnt_s3[ord(c) - ord('a')] += 1
        
        if cnt_s1_s2 != cnt_s3:
            return False
        
        memo = {}
        
        def backtrack(i1, i2):
            if (i1, i2) in memo:
                return memo[(i1, i2)]
            
            i3 = i1 + i2

            if i3 == len(s3):
                memo[(i1, i2)] = True
                return memo[(i1, i2)]
            elif i1 > len(s1) - 1 and i2 > len(s2) - 1:
                memo[(i1, i2)] = False
                return memo[(i1, i2)]

            if i1 < len(s1) and s1[i1] == s3[i3]:
                if backtrack(i1 + 1, i2):
                    memo[(i1, i2)] = True
                    return memo[(i1, i2)]
            if i2 < len(s2) and s2[i2] == s3[i3]:
                if backtrack(i1, i2 + 1):
                    memo[(i1, i2)] = True
                    return memo[(i1, i2)]

            memo[(i1, i2)] = False
            return memo[(i1, i2)]
        
        return backtrack(0, 0)