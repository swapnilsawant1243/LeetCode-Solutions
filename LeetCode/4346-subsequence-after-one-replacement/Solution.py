class Solution(object):
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)
        if n > m:
            return False

        # Earliest index in t where s[:i] finishes
        pref = [m] * (n + 1)
        pref[0] = -1
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i + 1] = j
            j += 1

        if pref[n] < m:  # Already a subsequence
            return True

        # Latest index in t where s[i:] starts
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Check if replacing s[i] leaves room in t between left & right matches
        for i in range(n):
            if pref[i] < m and suff[i + 1] > -1 and pref[i] + 1 < suff[i + 1]:
                return True

        return False