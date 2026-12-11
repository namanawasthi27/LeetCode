class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        i0 = 0  # chars of s matched with no replacement
        i1 = 0  # chars of s matched with at most one replacement

        for c in t:
            if i1 == m:
                break
            if s[i1] == c:
                i1 += 1
            i1 = max(i1, i0 + 1)  # use c as the wildcard for s[i0]
            if s[i0] == c:
                i0 += 1

        return i1 >= m