class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            j = 0

            while j < m:
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    break
                j += 1

            if j == m:
                return True

        return False