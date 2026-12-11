class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        i0 = 0  
        i1 = 0  

        for c in t:
            if i1 == m:
                break
            if s[i1] == c:
                i1 += 1
            i1 = max(i1, i0 + 1)  
            if s[i0] == c:
                i0 += 1

        return i1 >= m