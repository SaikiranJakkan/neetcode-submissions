class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counter1, counter2 = {}, {}

        for i in range(len(s)):
            counter1[s[i]] = 1 + counter1.get(s[i], 0)
            counter2[t[i]] = 1 + counter2.get(t[i], 0)

        for ch in counter1:
            if counter1[ch] != counter2.get(ch, 0):
                return False

        return True