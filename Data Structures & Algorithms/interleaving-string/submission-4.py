class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if (len(s1) + len(s2)) != len(s3):
            return False
        
        cnt_1_2 = [0] * 26
        cnt_3 = [0] * 26

        for c in s1:
            cnt_1_2[(ord(c) - ord('a'))] += 1
        for c in s2:
            cnt_1_2[(ord(c) - ord('a'))] += 1
        for c in s3:
            cnt_3[(ord(c) - ord('a'))] += 1
        
        if cnt_1_2 != cnt_3:
            return False
        
        dp = [[False for i2 in range(len(s2) + 1)] for i1 in range(len(s1) + 1)]
        dp[len(s1)][len(s2)] = True

        for i1 in range(len(s1), -1, -1):
            for i2 in range(len(s2), -1, -1):
                if i1 < len(s1) and s1[i1] == s3[i1 + i2] and dp[i1 + 1][i2]:
                    dp[i1][i2] = True
                if i2 < len(s2) and s2[i2] == s3[i1 + i2] and dp[i1][i2 + 1]:
                    dp[i1][i2] = True
        
        return dp[0][0]
