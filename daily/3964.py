class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        dp = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                lo = max(0, i - v)
                hi = min(n - 1, i + v)
                dp[lo] += 1
                dp[hi + 1] -= 1

        cur = 0
        for i in range(n):
            cur += dp[i]
            dp[i] = 1 if cur > 0 else 0

        out = 0
        i = 0
        while i < n:
            if not dp[i]:
                out += 1
                if i < n - 1 and not dp[i + 1]:
                    if i < n - 2 and not dp[i + 2]:
                        i += 3
                        continue
                    i += 2
                    continue
            i += 1
        return out