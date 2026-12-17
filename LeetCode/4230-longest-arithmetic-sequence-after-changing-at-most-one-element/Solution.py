class Solution:
    def longestArithmetic(self, v):
        n = len(v)

        dpl = [2]*n
        dpr = [2]*n

        ans = 2
        dpl[0] = 1

        for i in range(2,n):
            if v[i]-v[i-1] == v[i-1]-v[i-2]:
                dpl[i] = dpl[i-1] + 1
            else:
                dpl[i] = 2

        dpr[n-1] = 1

        for i in range(n-3,-1,-1):
            if v[i+1]-v[i] == v[i+2]-v[i+1]:
                dpr[i] = dpr[i+1] + 1
            else:
                dpr[i] = 2

        for i in range(n):

            if i:
                ans = max(ans , dpl[i-1] + 1)

            if i+1 < n:
                ans = max(ans , dpr[i+1] + 1)

            if i and i+1 < n:

                diff = v[i+1] - v[i-1]

                if diff % 2:
                    continue

                length = 1

                if i-2 >= 0 and v[i-1]-v[i-2] == diff//2:
                    length += dpl[i-1]
                else:
                    length += 1

                if i+2 < n and v[i+2]-v[i+1] == diff//2:
                    length += dpr[i+1]
                else:
                    length += 1

                ans = max(ans , length)

        return ans